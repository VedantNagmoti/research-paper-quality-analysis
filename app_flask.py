"""
Flask-based Research Paper Quality Analysis System
A professional academic analytics platform with comprehensive evaluation and reporting
"""

from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime
from io import BytesIO
from typing import Dict

from pdf_parser import extract_text_from_pdf, extract_sections
from scoring_engine import grammar_score, structure_score
from embedding_engine import novelty_score
from journal_model import predict_journal_area
from evaluation.rubric import EvaluationRubric
from evaluation.flow_analysis import FlowAnalyzer
from evaluation.claim_checker import ClaimChecker

# =====================================================
# FLASK SETUP
# =====================================================
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}

# Create directories if they don't exist
os.makedirs('uploads', exist_ok=True)
os.makedirs('reports', exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# =====================================================
# ROUTES
# =====================================================

@app.route('/')
def index():
    """Upload page."""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze uploaded PDF paper.
    Returns comprehensive analysis JSON.
    """
    try:
        # Validate upload
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '' or not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file. Please upload a PDF.'}), 400
        
        # Extract text and sections
        text = extract_text_from_pdf(file)
        sections = extract_sections(text)
        
        if not text or len(text.split()) < 100:
            return jsonify({'error': 'PDF extraction failed. Please check the file.'}), 400
        
        # ==================== COMPUTE SCORES ====================
        
        # 1. Grammar & Structure Scores
        grammar, grammar_details = grammar_score(text)
        structure, structure_details = structure_score(sections)
        
        # 2. Novelty & Comparative Analysis
        novelty, novelty_details = novelty_score(text)
        
        # 3. Structured Rubric Evaluation
        rubric = EvaluationRubric(text, sections)
        rubric_score, rubric_breakdown = rubric.evaluate()
        
        # Override language_quality with actual grammar score
        rubric_breakdown['scores']['language_quality'] = grammar
        rubric_breakdown['explanations']['language_quality'] = grammar_details.get('error_categories', {})
        
        # 4. Logical Flow Analysis
        flow_analyzer = FlowAnalyzer(sections)
        flow_rating, flow_score, flow_details = flow_analyzer.analyze()
        
        # 5. Claim-Evidence Consistency Check
        claim_checker = ClaimChecker(text, sections)
        consistency_score, claim_issues = claim_checker.check()
        
        # 6. Journal Recommendation
        demo_metrics = [20, 30, 50, 200, 3000, 10]  # SJR, CiteScore, etc.
        journal_area = predict_journal_area(demo_metrics)
        
        # ==================== BUILD COMPREHENSIVE RESPONSE ====================
        
        analysis_result = {
            'timestamp': datetime.now().isoformat(),
            'file_name': secure_filename(file.filename),
            'text_length': len(text.split()),
            'section_count': len(sections),
            
            # Core scores
            'scores': {
                'grammar': grammar,
                'structure': structure,
                'novelty': novelty,
                'rubric': rubric_score,
                'flow': flow_score,
                'consistency': consistency_score,
                'final_readiness': round((rubric_score + flow_score + consistency_score) / 3, 2)
            },
            
            # Detailed breakdowns
            'rubric_breakdown': rubric_breakdown,
            'grammar_details': grammar_details,
            'structure_details': structure_details,
            'novelty_details': novelty_details,
            'flow': {
                'rating': flow_rating,
                'score': flow_score,
                'details': flow_details,
            },
            'consistency': {
                'score': consistency_score,
                'issues': claim_issues,
                'issue_count': len(claim_issues),
            },
            
            # Section analysis
            'sections': {
                'present': structure_details['present'],
                'missing': structure_details['missing'],
                'lengths': structure_details['section_lengths'],
            },
            
            # Journal recommendation
            'journal_recommendation': {
                'area': journal_area,
                'metrics': ['SJR-index: 20', 'CiteScore: 30', 'H-index: 50'],
            },
            
            # Readiness assessment
            'readiness_level': rubric_breakdown['readiness_level'],
            'readiness_badge': _get_readiness_badge(rubric_breakdown['readiness_level']),
        }
        
        return jsonify(analysis_result), 200
        
    except Exception as e:
        print(f"Error in /analyze: {str(e)}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/dashboard')
def dashboard():
    """Results dashboard page."""
    return render_template('dashboard.html')

@app.route('/compare')
def compare():
    """Paper comparison page."""
    return render_template('compare.html')

@app.route('/export-report', methods=['POST'])
def export_report():
    """
    Export analysis as PDF reviewer report.
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No analysis data provided'}), 400
        
        # Generate PDF report
        pdf_buffer = _generate_pdf_report(data)
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f"reviewer_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )
        
    except Exception as e:
        print(f"Error in /export-report: {str(e)}")
        return jsonify({'error': f'Report generation failed: {str(e)}'}), 500

@app.route('/api/stats')
def api_stats():
    """Return system statistics (for dashboard info)."""
    return jsonify({
        'system_version': '2.0',
        'evaluation_dimensions': 6,
        'max_file_size': '50MB',
        'supported_format': 'PDF',
    })

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def _get_readiness_badge(readiness_level: str) -> Dict:
    """Map readiness level to badge styling."""
    badge_map = {
        "High-Impact Ready": {"color": "#10b981", "icon": "⭐⭐⭐"},
        "Journal-Ready": {"color": "#3b82f6", "icon": "⭐⭐"},
        "Conference-Ready": {"color": "#8b5cf6", "icon": "⭐"},
        "Pre-Submission": {"color": "#f59e0b", "icon": "◐"},
        "Draft": {"color": "#ef4444", "icon": "◯"},
    }
    return badge_map.get(readiness_level, {"color": "#6b7280", "icon": "?"})

def _generate_pdf_report(analysis_data: Dict) -> BytesIO:
    """
    Generate PDF reviewer report from analysis data.
    Uses reportlab for professional PDF generation.
    """
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
        
        # Create PDF buffer
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1e3a8a'),
            spaceAfter=30,
            alignment=TA_CENTER,
        )
        
        section_style = ParagraphStyle(
            'SectionHead',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1e40af'),
            spaceAfter=12,
            spaceBefore=12,
        )
        
        # Title
        story.append(Paragraph("📊 Research Paper Quality Analysis Report", title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # File information
        file_info = f"<b>File:</b> {analysis_data.get('file_name', 'Unknown')}<br/>" \
                   f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>" \
                   f"<b>Word Count:</b> {analysis_data.get('text_length', 0):,}"
        story.append(Paragraph(file_info, styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Summary scores
        story.append(Paragraph("📈 Overall Scores", section_style))
        scores = analysis_data.get('scores', {})
        scores_table_data = [
            ['Metric', 'Score'],
            ['Grammar Quality', f"{scores.get('grammar', 0)}/100"],
            ['Structure Completeness', f"{scores.get('structure', 0)}%"],
            ['Novelty', f"{scores.get('novelty', 0)}"],
            ['Rubric Score', f"{scores.get('rubric', 0)}/100"],
            ['Logical Flow', f"{scores.get('flow', 0)}/100"],
            ['Claim-Evidence Consistency', f"{scores.get('consistency', 0)}/100"],
            ['Final Readiness', f"{scores.get('final_readiness', 0)}%"],
        ]
        
        t = Table(scores_table_data, colWidths=[3*inch, 2*inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.3*inch))
        
        # Readiness Assessment
        readiness = analysis_data.get('readiness_level', 'Unknown')
        story.append(Paragraph(f"✅ Readiness Level: <b>{readiness}</b>", section_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Sections Present
        story.append(Paragraph("📂 Paper Structure", section_style))
        sections_info = analysis_data.get('sections', {})
        present = sections_info.get('present', [])
        missing = sections_info.get('missing', [])
        
        sections_text = f"<b>Present:</b> {', '.join(present)}<br/>"
        if missing:
            sections_text += f"<b>Missing:</b> {', '.join(missing)}"
        story.append(Paragraph(sections_text, styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Key Issues
        consistency = analysis_data.get('consistency', {})
        issues = consistency.get('issues', [])
        
        if issues:
            story.append(Paragraph("⚠️ Key Issues & Suggestions", section_style))
            for i, issue in enumerate(issues[:5], 1):
                issue_text = f"<b>{i}. {issue.get('type', 'Issue').replace('_', ' ').title()}</b><br/>" \
                           f"<i>{issue.get('text', '')[:80]}...</i><br/>" \
                           f"→ {issue.get('suggestion', '')}"
                story.append(Paragraph(issue_text, styles['Normal']))
                story.append(Spacer(1, 0.1*inch))
            story.append(Spacer(1, 0.2*inch))
        
        # Journal Recommendation
        journal = analysis_data.get('journal_recommendation', {})
        story.append(Paragraph("📚 Journal Recommendation", section_style))
        journal_text = f"<b>Recommended Area:</b> {journal.get('area', 'Interdisciplinary')}"
        story.append(Paragraph(journal_text, styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Footer
        story.append(Paragraph(
            "<i>This report was generated by the Research Paper Quality Analysis System. "
            "Scores are computed using AI/ML models and should be reviewed by domain experts.</i>",
            styles['Normal']
        ))
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        return buffer
        
    except ImportError:
        # Fallback: return simple text report as PDF
        buffer = BytesIO()
        buffer.write(b"PDF generation requires reportlab. Please install: pip install reportlab\n\n")
        buffer.write(json.dumps(analysis_data, indent=2).encode())
        buffer.seek(0)
        return buffer

# =====================================================
# ERROR HANDLERS
# =====================================================

@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': 'File too large. Maximum size is 50MB.'}), 413

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Page not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# =====================================================
# RUN APPLICATION
# =====================================================

if __name__ == '__main__':
    # Development server
    app.run(debug=True, host='0.0.0.0', port=5000)

# 📘 Research Paper Quality Analysis System

A professional, AI-powered academic analytics platform for evaluating research papers. Transform your paper submission process with comprehensive quality analysis, novelty detection, and journal recommendations.

## ✨ Features

### 🎯 Multi-Dimensional Evaluation
- **Grammar & Language Quality** - Uses LanguageTool and spaCy NLP
- **Structural Completeness** - Validates presence of academic sections
- **Novelty & Innovation** - Compares embeddings against reference papers
- **Logical Flow & Coherence** - Analyzes objective→method→results→conclusion alignment
- **Claim-Evidence Consistency** - Flags unsupported claims
- **Structured Rubric Scoring** - Journal-style evaluation across 6 dimensions

### 📊 Advanced Analytics Dashboard
- Real-time score visualization with Chart.js
- Multi-dimensional radar charts
- Readiness level assessment (Draft → High-Impact Ready)
- Section completeness analysis
- Issue identification with actionable suggestions

### 🔍 Comparative Intelligence
- Similarity analysis with reference papers
- Top-K similar paper identification
- Comparative metrics visualization
- Novelty insights and positioning

### 📥 PDF Export
- Professional reviewer report generation
- Formatted scores, charts, and recommendations
- Improvement roadmap
- Journal suitability predictions

### 🧠 Explainability
- How each metric is calculated
- Transparent AI/ML methodology
- Educational insights for researchers

## 📋 System Architecture

```
Research Paper Quality Analysis/
├── app_flask.py                    # Flask backend (main application)
├── run.py                          # Startup script
│
├── Core Analysis Modules:
├── pdf_parser.py                   # PDF extraction & section parsing
├── scoring_engine.py               # Grammar & structure scoring
├── embedding_engine.py             # Novelty & similarity analysis
├── journal_model.py                # Journal recommendation ML model
│
├── evaluation/                     # Advanced evaluation modules
│   ├── rubric.py                   # Structured evaluation rubric
│   ├── flow_analysis.py            # Logical flow analyzer
│   └── claim_checker.py            # Claim-evidence validator
│
├── templates/                      # Jinja2 HTML templates
│   ├── base.html                   # Layout template
│   ├── index.html                  # Upload page
│   ├── dashboard.html              # Results dashboard
│   └── compare.html                # Comparison view
│
├── static/
│   ├── css/style.css               # Modern academic styling
│   └── js/
│       ├── charts.js               # Chart rendering utilities
│       └── compare.js              # Comparison logic
│
├── uploads/                        # Temporary PDF storage
├── reports/                        # Generated PDF reports
│
└── requirements.txt                # Python dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Clone or navigate to the project:**
   ```bash
   cd "Research Paper Quality Analysis"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download spaCy model:**
   ```bash
   python -m spacy download en_core_web_sm
   ```

### Running the Application

```bash
python run.py
```

The application will start at: **http://localhost:5000**

- **Upload Page:** http://localhost:5000/
- **Dashboard:** http://localhost:5000/dashboard
- **Comparison:** http://localhost:5000/compare

## 📖 Usage Guide

### 1. Upload & Analysis
1. Navigate to the home page
2. Drag-and-drop your PDF or click to select
3. The system analyzes the paper across multiple dimensions
4. Results load automatically

### 2. Dashboard Exploration
- **Metrics Grid:** View overall scores at a glance
- **Progress Ring:** Publication readiness percentage
- **Charts:** Bar, pie, radar, and section completeness charts
- **Rubric Breakdown:** Detailed scoring for each dimension
- **Flow Analysis:** Coherence between sections
- **Issues & Suggestions:** Actionable improvement items
- **Journal Recommendations:** Suitable research domains
- **Improvement Roadmap:** Prioritized action items

### 3. Comparison View
- See how your paper compares to similar papers
- Identify unique contributions
- View strength and weakness dimensions
- Get positioning insights

### 4. Export Report
- Download PDF reviewer report
- Includes scores, charts, feedback, and recommendations
- Professional formatting for submission

## 🔍 How Scoring Works

### Grammar Quality (0-100)
Evaluates:
- Grammatical errors
- Style issues
- Language clarity
- Error density per 1000 words

### Structure Completeness (0-100%)
Validates presence of:
- Abstract
- Introduction
- Methodology
- Results
- Conclusion

### Novelty Score (0-1)
Uses SentenceTransformer embeddings:
- Compares paper against reference corpus
- Calculates semantic similarity
- Returns 1-similarity as novelty metric

### Rubric Scoring (0-100, weighted)
Evaluates 6 dimensions:
1. **Abstract Clarity** (10%)
2. **Problem Definition** (15%)
3. **Methodology Rigor** (25%)
4. **Results & Analysis** (25%)
5. **Novelty & Contribution** (15%)
6. **Language Quality** (10%)

### Logical Flow (0-100)
Checks:
- Objective-method alignment
- Method-result alignment
- Result-conclusion alignment
- Introduction-conclusion symmetry

### Claim-Evidence Consistency (0-100)
Identifies:
- Strong claims without citations
- Missing quantitative evidence
- Uncited factual statements

## 📚 Publication Readiness Levels

| Level | Threshold | Meaning |
|-------|-----------|---------|
| **Draft** | < 50% | Substantial revisions needed |
| **Pre-Submission** | 50-70% | Ready for internal review |
| **Conference-Ready** | 70-80% | Suitable for conference submission |
| **Journal-Ready** | 80-90% | Ready for journal submission |
| **High-Impact Ready** | 90%+ | Elite journal ready |

## 🧠 AI/ML Technologies

- **NLP:** spaCy for linguistic analysis
- **Grammar:** LanguageTool for error detection
- **Embeddings:** SentenceTransformer (all-MiniLM-L6-v2)
- **Vector DB:** ChromaDB for similarity search
- **ML Model:** RandomForestClassifier for journal prediction
- **Frontend Charts:** Chart.js & Plotly.js

## 📊 Data Privacy

✅ **Your papers are NOT stored or shared**
- PDFs processed locally only
- Embeddings used only for novelty comparison
- No cloud transmission
- Results stored in browser session only

## 🛠️ API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Upload page |
| `/analyze` | POST | Analyze PDF |
| `/dashboard` | GET | Results dashboard |
| `/compare` | GET | Comparison view |
| `/export-report` | POST | Generate PDF report |
| `/api/stats` | GET | System statistics |

## 🔧 Configuration

### Flask Settings
Edit `app_flask.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # Max upload size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}
```

### Debug Mode
```python
app.run(debug=True)  # Development
app.run(debug=False) # Production
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change port in run.py:
app.run(port=5001)
```

### Missing spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### Permission Errors
Ensure write access to `uploads/` and `reports/` directories.

### PDF Extraction Issues
- Verify PDF is text-based (not scanned)
- Check file size (max 50MB)
- Ensure PDF is not encrypted

## 📈 Performance

- **Analysis Time:** 5-15 seconds per paper
- **Dashboard Load:** < 1 second
- **Max PDF Size:** 50MB
- **Concurrent Users:** Limited by Flask development server

## 🚀 Production Deployment

For production use, consider:

1. **WSGI Server:**
   ```bash
   pip install gunicorn
   gunicorn app_flask:app
   ```

2. **Reverse Proxy:** nginx
3. **Database:** PostgreSQL for persistence
4. **Caching:** Redis for performance
5. **Security:** HTTPS, rate limiting, input validation

## 📝 License

Academic use only. Not for commercial redistribution.

## 🤝 Contributing

Report issues and suggest improvements via GitHub issues.

## 📧 Support

For questions or issues, consult the documentation or review the code comments.

---

**Built with ❤️ for academic excellence**

*Last Updated: December 2025*

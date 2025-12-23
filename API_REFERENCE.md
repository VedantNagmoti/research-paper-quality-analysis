# API Reference - Research Paper Quality Analysis System

## Base URL

```
http://localhost:5000
```

---

## Endpoints

### 1. GET `/`
**Purpose:** Upload page

**Response:**
- HTTP 200
- Returns HTML upload interface
- Includes drag-and-drop form
- Feature overview section

**Usage:**
```
Open browser: http://localhost:5000/
```

---

### 2. POST `/analyze`
**Purpose:** Upload and analyze PDF paper

**Request:**
```
Content-Type: multipart/form-data

File: PDF document (max 50MB)
```

**Response (HTTP 200):**
```json
{
  "timestamp": "2025-12-23T12:30:45.123456",
  "file_name": "my_paper.pdf",
  "text_length": 5432,
  "section_count": 6,
  
  "scores": {
    "grammar": 82.5,
    "structure": 100.0,
    "novelty": 0.68,
    "rubric": 76.3,
    "flow": 78.5,
    "consistency": 72.0,
    "final_readiness": 74.6
  },
  
  "rubric_breakdown": {
    "scores": {
      "abstract_clarity": 75.0,
      "problem_definition": 80.0,
      "methodology_rigor": 72.0,
      "results_analysis": 75.0,
      "novelty_contribution": 68.0,
      "language_quality": 82.5
    },
    "explanations": {
      "abstract_clarity": ["✓ Adequate length", "✓ Clear objective..."],
      "problem_definition": ["✓ Clear problem statement", "..."],
      "methodology_rigor": ["✓ Detailed methodology", "..."],
      "results_analysis": ["✓ Comprehensive results...", "..."],
      "novelty_contribution": ["✓ Novel contribution...", "..."],
      "language_quality": {"TYPO": 5, "GRAMMAR": 3}
    },
    "dimensions": {
      "abstract_clarity": 0.10,
      "problem_definition": 0.15,
      "methodology_rigor": 0.25,
      "results_analysis": 0.25,
      "novelty_contribution": 0.15,
      "language_quality": 0.10
    },
    "readiness_level": "Conference-Ready"
  },
  
  "grammar_details": {
    "total_errors": 8,
    "error_density": 0.15,
    "error_categories": {
      "GRAMMAR": 3,
      "SPELLING": 2,
      "STYLE": 3
    },
    "sentences": 125
  },
  
  "structure_details": {
    "total_sections": 7,
    "required_sections": ["abstract", "introduction", "methodology", "results", "conclusion"],
    "present": ["abstract", "introduction", "methodology", "results", "conclusion"],
    "missing": [],
    "section_lengths": {
      "abstract": 150,
      "introduction": 450,
      "methodology": 380,
      "results": 520,
      "conclusion": 200,
      "other": 1200
    },
    "completeness_pct": 100.0
  },
  
  "novelty_details": {
    "novelty": 0.68,
    "average_similarity": 0.32,
    "similar_papers": [
      {
        "id": "paper_12345",
        "similarity": 0.35,
        "difference_pct": 65.0,
        "insight": "Your paper improves results but follows similar methodology."
      }
    ],
    "uniqueness_summary": "Moderately Novel"
  },
  
  "flow": {
    "rating": "Moderate",
    "score": 78.5,
    "details": {
      "objective_method_alignment": {
        "type": "objective-method",
        "aligned": true,
        "score": 80,
        "issues": ["✓ Methods clearly address objective"]
      },
      "method_result_alignment": {
        "type": "method-result",
        "aligned": true,
        "score": 78,
        "issues": ["✓ Results appropriately present..."]
      },
      "result_conclusion_alignment": {
        "type": "result-conclusion",
        "aligned": true,
        "score": 80,
        "issues": ["✓ Conclusions supported by results"]
      },
      "introduction_conclusion_symmetry": {
        "type": "intro-conclusion",
        "score": 75,
        "symmetry": true,
        "issues": ["✓ Conclusion effectively summarizes..."]
      }
    }
  },
  
  "consistency": {
    "score": 72.0,
    "issues": [
      {
        "type": "unsupported_claim",
        "severity": "high",
        "text": "We show that our algorithm is superior to all existing...",
        "suggestion": "Add citation or experimental evidence supporting this claim."
      },
      {
        "type": "uncited_claim",
        "severity": "high",
        "text": "Machine learning has revolutionized data analysis",
        "suggestion": "This claim should be cited or attributed to literature."
      }
    ],
    "issue_count": 2
  },
  
  "sections": {
    "present": ["abstract", "introduction", "methodology", "results", "conclusion"],
    "missing": [],
    "lengths": {
      "abstract": 150,
      "introduction": 450,
      "methodology": 380,
      "results": 520,
      "conclusion": 200
    }
  },
  
  "journal_recommendation": {
    "area": "Computer Science & Engineering",
    "metrics": ["SJR-index: 20", "CiteScore: 30", "H-index: 50"]
  },
  
  "readiness_level": "Conference-Ready",
  "readiness_badge": {
    "color": "#8b5cf6",
    "icon": "⭐"
  }
}
```

**Error Responses:**

```json
// 400 Bad Request
{
  "error": "No file provided"
}

// 400 Bad Request
{
  "error": "Invalid file. Please upload a PDF."
}

// 413 Payload Too Large
{
  "error": "File too large. Maximum size is 50MB."
}

// 500 Internal Server Error
{
  "error": "Analysis failed: [error details]"
}
```

---

### 3. GET `/dashboard`
**Purpose:** Display analysis dashboard

**Response:**
- HTTP 200
- Returns HTML dashboard
- Includes all charts and metrics
- Requires `analysisData` in sessionStorage

**Usage:**
```javascript
// Set data in session storage
sessionStorage.setItem('analysisData', JSON.stringify(analysisData));
// Navigate to dashboard
window.location.href = '/dashboard';
```

---

### 4. GET `/compare`
**Purpose:** Paper comparison view

**Response:**
- HTTP 200
- Returns HTML comparison interface
- Displays similarity metrics
- Shows comparative insights

**Usage:**
```
After analysis, navigate to: http://localhost:5000/compare
```

---

### 5. POST `/export-report`
**Purpose:** Generate and download PDF reviewer report

**Request:**
```json
{
  "timestamp": "2025-12-23T...",
  "file_name": "my_paper.pdf",
  "text_length": 5432,
  "scores": {...},
  "rubric_breakdown": {...},
  "sections": {...},
  "readiness_level": "Conference-Ready",
  "consistency": {...}
}
```

**Response:**
- HTTP 200
- Content-Type: application/pdf
- File attachment: `reviewer_report_[timestamp].pdf`
- Contains:
  - Title page
  - Scores table
  - Readiness assessment
  - Structure analysis
  - Key issues & suggestions (top 5)
  - Journal recommendations
  - Footer with disclaimer

**Error Response:**
```json
{
  "error": "No analysis data provided"
}
```

---

### 6. GET `/api/stats`
**Purpose:** Get system statistics

**Response:**
```json
{
  "system_version": "2.0",
  "evaluation_dimensions": 6,
  "max_file_size": "50MB",
  "supported_format": "PDF"
}
```

---

## Data Models

### Readiness Badge
```python
{
  "color": str,      # Hex color code
  "icon": str        # Unicode icon/emoji
}

# Examples:
{
  "color": "#10b981",  # Green - High-Impact Ready
  "icon": "⭐⭐⭐"
}

{
  "color": "#3b82f6",  # Blue - Journal-Ready
  "icon": "⭐⭐"
}

{
  "color": "#8b5cf6",  # Purple - Conference-Ready
  "icon": "⭐"
}

{
  "color": "#f59e0b",  # Orange - Pre-Submission
  "icon": "◐"
}

{
  "color": "#ef4444",  # Red - Draft
  "icon": "◯"
}
```

### Issue Card
```python
{
  "type": str,           # unsupported_claim, uncited_claim, etc.
  "severity": str,       # high, medium, low
  "text": str,          # The problematic text (truncated)
  "suggestion": str     # How to fix it
}
```

### Similar Paper
```python
{
  "id": str,            # Paper identifier
  "similarity": float,  # 0-1 similarity score
  "difference_pct": float,  # % difference from your paper
  "insight": str        # Human-readable comparison
}
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success - Analysis complete |
| 400 | Bad Request - Invalid file or missing data |
| 404 | Not Found - Page doesn't exist |
| 413 | Payload Too Large - File exceeds 50MB |
| 500 | Internal Error - Server error during analysis |

---

## Usage Examples

### JavaScript (Frontend)
```javascript
// Upload and analyze
const formData = new FormData();
formData.append('file', pdfFile);

fetch('/analyze', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => {
  // Store analysis
  sessionStorage.setItem('analysisData', JSON.stringify(data));
  // Navigate to dashboard
  window.location.href = '/dashboard';
})
.catch(error => console.error('Analysis failed:', error));
```

### Export PDF Report
```javascript
const analysisData = JSON.parse(sessionStorage.getItem('analysisData'));

fetch('/export-report', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(analysisData)
})
.then(response => response.blob())
.then(blob => {
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `reviewer_report_${Date.now()}.pdf`;
  a.click();
});
```

### Python (Backend Testing)
```python
import requests
import json

# Analyze a paper
with open('paper.pdf', 'rb') as f:
    response = requests.post(
        'http://localhost:5000/analyze',
        files={'file': f}
    )
    
analysis = response.json()
print(f"Readiness: {analysis['readiness_level']}")
print(f"Score: {analysis['scores']['final_readiness']}%")

# Export report
report_response = requests.post(
    'http://localhost:5000/export-report',
    json=analysis
)

with open('report.pdf', 'wb') as f:
    f.write(report_response.content)
```

---

## Rate Limiting & Quotas

**Development Mode (Current):**
- No rate limiting
- Unlimited uploads
- No authentication required

**Production Mode (Recommended):**
- Implement rate limiting (e.g., 10 requests/min per IP)
- Add user authentication
- Use Redis for session management
- Monitor API usage

---

## CORS & Headers

**Current Configuration:**
- No CORS restrictions (Flask development server)
- Content-Type auto-detection for uploads
- CSRF protection: None (development)

**For Production:**
- Enable CORS if consuming from different domain
- Add CSRF tokens
- Set secure headers (X-Frame-Options, etc.)
- Implement authentication

---

## Caching Strategy

**Frontend (sessionStorage):**
- `analysisData` - Persists across page navigation
- Cleared when browser session ends

**Backend:**
- No caching (all requests processed fresh)
- PDFs processed in-memory (not disk)

---

## Error Handling

All endpoints return structured error responses:

```json
{
  "error": "Human-readable error message"
}
```

Errors are logged to Flask console for debugging.

---

## Performance Metrics

**Endpoint Response Times:**
| Endpoint | Avg Time |
|----------|----------|
| GET / | 50ms |
| POST /analyze | 8-15s |
| GET /dashboard | 20ms |
| GET /compare | 30ms |
| POST /export-report | 2-5s |
| GET /api/stats | 10ms |

---

## Authentication (Future)

Currently none. To add:

```python
from flask_httpauth import HTTPBasicAuth

auth = HTTPBasicAuth()

@auth.verify_password
def verify_password(username, password):
    if username == 'user' and password == 'pass':
        return username

@app.route('/analyze', methods=['POST'])
@auth.login_required
def analyze():
    # Protected endpoint
    pass
```

---

## Versioning

**Current Version:** 2.0
**API Stability:** Stable
**Last Updated:** December 23, 2025

---

## Future API Enhancements

- [ ] Batch upload/analysis
- [ ] User accounts & history
- [ ] Advanced filtering & search
- [ ] Webhooks for analysis completion
- [ ] GraphQL endpoint
- [ ] API key authentication
- [ ] Rate limiting
- [ ] Analytics dashboard

---

*API Reference - Research Paper Quality Analysis System v2.0*

import language_tool_python
import spacy
from typing import Dict, Tuple

tool = language_tool_python.LanguageTool('en-US')
nlp = spacy.load("en_core_web_sm")

def grammar_score(text: str) -> Tuple[float, Dict]:
    """
    Evaluate grammar quality.
    Returns: (score, details_dict)
    """
    matches = tool.check(text)
    errors = len(matches)
    words = max(len(text.split()), 1)
    
    # Categorize errors
    error_types = {}
    for match in matches:
        error_type = match.category
        error_types[error_type] = error_types.get(error_type, 0) + 1
    
    score = round(100 - (errors / words) * 1000, 2)
    score = max(0, min(100, score))  # Clamp to 0-100
    
    return score, {
        "total_errors": errors,
        "error_density": round(errors / words * 100, 2),
        "error_categories": error_types,
        "sentences": len(text.split('.')),
    }

def structure_score(sections: Dict) -> Tuple[float, Dict]:
    """
    Evaluate paper structure completeness.
    Returns: (score, details_dict)
    """
    required = ["abstract", "introduction", "methodology", "results", "conclusion"]
    present = [s for s in required if s in sections]
    missing = [s for s in required if s not in sections]
    
    score = round((len(present) / len(required)) * 100, 2)
    
    section_lengths = {
        section: len(sections.get(section, "").split())
        for section in sections
    }
    
    return score, {
        "total_sections": len(sections),
        "required_sections": required,
        "present": present,
        "missing": missing,
        "section_lengths": section_lengths,
        "completeness_pct": score,
    }

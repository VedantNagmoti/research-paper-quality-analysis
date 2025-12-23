"""
Claim-Evidence consistency checking.
Detects strong claims without citations or evidence.
"""

import re
from typing import Dict, List, Tuple

class ClaimChecker:
    """Identifies and flags claims without sufficient evidence."""
    
    STRONG_CLAIM_MARKERS = [
        "we show", "we demonstrate", "we prove", "we establish",
        "this paper presents", "this work introduces", "we propose",
        "clearly", "obviously", "undoubtedly", "certainly", "definitely",
        "best", "optimal", "superior", "breakthrough", "revolutionary",
    ]
    
    EVIDENCE_MARKERS = [
        "cite", "citation", "reference", "figure", "table", "result",
        "experiment", "study", "data", "evidence", "analysis", "demonstrate"
    ]
    
    def __init__(self, text: str, sections: Dict[str, str]):
        self.text = text
        self.sections = sections
        self.issues = []
        self.score = 100
        
    def check(self) -> Tuple[float, List[Dict]]:
        """
        Check for claim-evidence consistency.
        Returns: (consistency_score, list_of_issues)
        """
        sentences = re.split(r'[.!?]+', self.text)
        
        for idx, sentence in enumerate(sentences):
            if not sentence.strip():
                continue
                
            # Check for strong claims
            if self._is_strong_claim(sentence):
                if not self._has_evidence(sentence):
                    issue = {
                        "type": "unsupported_claim",
                        "severity": "high",
                        "text": sentence.strip()[:100],
                        "suggestion": "Add citation or evidence to support this claim.",
                    }
                    self.issues.append(issue)
                    self.score -= 10
        
        # Check for missing quantitative evidence
        results_section = self.sections.get("results", "")
        numbers = re.findall(r'\d+\.?\d*', results_section)
        
        if len(numbers) < 5:
            issue = {
                "type": "insufficient_quantitative_evidence",
                "severity": "medium",
                "text": "Results section has few numerical values",
                "suggestion": "Include more quantitative results, metrics, or statistical measures.",
            }
            self.issues.append(issue)
            self.score -= 5
        
        # Check for claims without citations in intro/discussion
        intro = self.sections.get("introduction", "")
        claims_no_refs = self._find_uncited_claims(intro)
        
        for claim in claims_no_refs:
            issue = {
                "type": "uncited_claim",
                "severity": "high",
                "text": claim[:100],
                "suggestion": "This claim should be cited or attributed to existing literature.",
            }
            self.issues.append(issue)
            self.score -= 8
        
        # Ensure score stays in valid range
        self.score = max(0, min(100, self.score))
        
        return round(self.score, 2), self.issues[:10]  # Return top 10 issues
    
    def _is_strong_claim(self, sentence: str) -> bool:
        """Check if sentence contains strong claim language."""
        sentence_lower = sentence.lower()
        return any(marker in sentence_lower for marker in self.STRONG_CLAIM_MARKERS)
    
    def _has_evidence(self, sentence: str) -> bool:
        """Check if sentence contains evidence markers."""
        sentence_lower = sentence.lower()
        
        # Look for citations (indicated by brackets or parentheses)
        if re.search(r'[\[\(].*?[\]\)]', sentence):
            return True
        
        # Look for evidence keywords
        if any(marker in sentence_lower for marker in self.EVIDENCE_MARKERS):
            return True
        
        return False
    
    def _find_uncited_claims(self, section: str) -> List[str]:
        """Find claims in section that aren't cited."""
        uncited = []
        sentences = re.split(r'[.!?]+', section)
        
        for sentence in sentences:
            if not sentence.strip():
                continue
            
            # Look for factual claims without brackets/parentheses
            if (any(kw in sentence.lower() for kw in ["research", "study", "find", "show"]) and
                not re.search(r'[\[\(].*?[\]\)]', sentence)):
                uncited.append(sentence.strip())
        
        return uncited[:5]  # Return top 5

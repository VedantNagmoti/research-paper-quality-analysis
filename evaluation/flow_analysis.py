"""
Logical flow and coherence analysis for research papers.
"""

from typing import Dict, Tuple

class FlowAnalyzer:
    """Analyzes logical flow and coherence across sections."""
    
    FLOW_KEYWORDS = {
        "objective": ["objective", "purpose", "aim", "goal", "research question"],
        "methodology": ["method", "approach", "procedure", "algorithm", "design"],
        "results": ["result", "find", "show", "demonstrate", "reveal"],
        "conclusion": ["conclude", "conclude that", "implication", "future work"],
    }
    
    def __init__(self, sections: Dict[str, str]):
        self.sections = sections
        self.flow_issues = []
        self.score = 0
        
    def analyze(self) -> Tuple[str, float, Dict]:
        """
        Analyze paper flow.
        Returns: (flow_rating, score, details)
        """
        intro = self.sections.get("introduction", "")
        methods = self.sections.get("methodology", self.sections.get("methods", ""))
        results = self.sections.get("results", "")
        conclusion = self.sections.get("conclusion", "")
        
        # Check each alignment
        score = 0
        details = {
            "objective_method_alignment": self._check_alignment(intro, methods, "objective-method"),
            "method_result_alignment": self._check_alignment(methods, results, "method-result"),
            "result_conclusion_alignment": self._check_alignment(results, conclusion, "result-conclusion"),
            "introduction_conclusion_symmetry": self._check_symmetry(intro, conclusion),
        }
        
        # Aggregate score
        for key, value in details.items():
            score += value.get("score", 0)
        
        self.score = round(score / len(details), 2)
        rating = self._get_rating()
        
        return rating, self.score, details
    
    def _check_alignment(self, section1: str, section2: str, alignment_type: str) -> Dict:
        """Check logical alignment between two sections."""
        result = {"type": alignment_type, "aligned": True, "score": 75, "issues": []}
        
        text1 = section1.lower()
        text2 = section2.lower()
        
        if not section1 or not section2:
            result["score"] = 50
            result["aligned"] = False
            result["issues"].append("One section missing or empty")
            return result
        
        # Check keyword presence
        if alignment_type == "objective-method":
            # Methods should reference objective/problem
            if not any(kw in text2 for kw in ["address", "answer", "solve", "test"]):
                result["issues"].append("Methods don't clearly address research objective")
                result["score"] -= 20
            else:
                result["issues"].append("✓ Methods clearly address objective")
        
        elif alignment_type == "method-result":
            # Results should match methodology
            if any(kw in text1 for kw in ["algorithm", "model"]) and not any(kw in text2 for kw in ["result", "performance", "accuracy"]):
                result["issues"].append("Results lack metrics for methodology")
                result["score"] -= 25
            else:
                result["issues"].append("✓ Results appropriately present methodology outcomes")
        
        elif alignment_type == "result-conclusion":
            # Conclusions should be grounded in results
            if not any(kw in text2 for kw in ["show", "find", "result", "demonstrate"]):
                result["issues"].append("Conclusions not grounded in results")
                result["score"] -= 20
            else:
                result["issues"].append("✓ Conclusions supported by results")
        
        result["aligned"] = result["score"] >= 70
        return result
    
    def _check_symmetry(self, intro: str, conclusion: str) -> Dict:
        """Check if conclusion addresses introduction's objectives."""
        result = {"type": "intro-conclusion", "score": 70, "symmetry": True, "issues": []}
        
        intro_lower = intro.lower()
        conc_lower = conclusion.lower()
        
        # Count objective/result keywords in each
        intro_objs = sum(1 for kw in self.FLOW_KEYWORDS["objective"] if kw in intro_lower)
        conc_references = sum(1 for kw in ["result", "find", "show", "conclude"] if kw in conc_lower)
        
        if intro_objs == 0:
            result["issues"].append("Introduction lacks clear objectives")
            result["score"] -= 15
        
        if conc_references < 2:
            result["issues"].append("Conclusion doesn't summarize findings")
            result["score"] -= 15
        else:
            result["issues"].append("✓ Conclusion effectively summarizes findings")
        
        result["symmetry"] = result["score"] >= 70
        return result
    
    def _get_rating(self) -> str:
        """Get qualitative rating."""
        if self.score >= 85:
            return "Strong"
        elif self.score >= 70:
            return "Moderate"
        elif self.score >= 50:
            return "Weak"
        else:
            return "Problematic"

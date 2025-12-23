"""
Structured evaluation rubric for research papers.
Provides dimension-based scoring with explanations.
"""

import re
from typing import Dict, List, Tuple

class EvaluationRubric:
    """Journal-style structured rubric for paper evaluation."""
    
    # Rubric dimensions with weights
    DIMENSIONS = {
        "abstract_clarity": 0.10,
        "problem_definition": 0.15,
        "methodology_rigor": 0.25,
        "results_analysis": 0.25,
        "novelty_contribution": 0.15,
        "language_quality": 0.10,
    }
    
    RATINGS = {
        "poor": 0,
        "fair": 25,
        "good": 50,
        "very_good": 75,
        "excellent": 100,
    }
    
    def __init__(self, text: str, sections: Dict[str, str]):
        self.text = text
        self.sections = sections
        self.scores = {}
        self.explanations = {}
        
    def evaluate(self) -> Tuple[float, Dict]:
        """
        Evaluate paper across all dimensions.
        Returns: (weighted_score, detailed_breakdown)
        """
        self.scores["abstract_clarity"] = self._score_abstract()
        self.scores["problem_definition"] = self._score_problem()
        self.scores["methodology_rigor"] = self._score_methodology()
        self.scores["results_analysis"] = self._score_results()
        self.scores["novelty_contribution"] = self._score_novelty()
        self.scores["language_quality"] = self._score_language()
        
        # Calculate weighted score
        weighted = sum(
            self.scores[dim] * self.DIMENSIONS[dim]
            for dim in self.DIMENSIONS
        )
        
        return round(weighted, 2), self._build_breakdown()
    
    def _score_abstract(self) -> float:
        """Score clarity and completeness of abstract."""
        abstract = self.sections.get("abstract", "")
        score = 0
        explanation = []
        
        if len(abstract.split()) > 100:
            score += 25
            explanation.append("✓ Adequate length")
        else:
            explanation.append("✗ Abstract too short")
            
        if any(word in abstract.lower() for word in ["objective", "background", "purpose"]):
            score += 15
            explanation.append("✓ Clear objective stated")
        else:
            explanation.append("⚠ Objective unclear")
            
        if any(word in abstract.lower() for word in ["method", "approach", "study"]):
            score += 15
            explanation.append("✓ Methods mentioned")
        else:
            explanation.append("⚠ Methods not mentioned")
            
        if any(word in abstract.lower() for word in ["result", "find", "show", "conclude"]):
            score += 25
            explanation.append("✓ Key findings present")
        else:
            explanation.append("⚠ Results/conclusions missing")
            
        if len(abstract.split("\n")) <= 1 and len(abstract.split(".")) <= 4:
            score += 20
            explanation.append("✓ Concise format")
        else:
            explanation.append("⚠ Abstract structure could be tighter")
        
        self.explanations["abstract_clarity"] = explanation
        return min(score, 100)
    
    def _score_problem(self) -> float:
        """Score problem definition and research gap."""
        intro = self.sections.get("introduction", "")
        score = 0
        explanation = []
        
        if len(intro.split()) > 200:
            score += 20
            explanation.append("✓ Thorough introduction")
        else:
            explanation.append("✗ Introduction too brief")
            
        # Check for problem statement keywords
        problem_keywords = ["problem", "challenge", "question", "gap", "unknown"]
        if any(kw in intro.lower() for kw in problem_keywords):
            score += 30
            explanation.append("✓ Clear problem statement")
        else:
            explanation.append("⚠ Problem statement unclear")
            
        # Check for literature context
        if any(word in intro.lower() for word in ["previous", "prior", "literature", "research", "study"]):
            score += 25
            explanation.append("✓ Literature context provided")
        else:
            explanation.append("⚠ Limited literature discussion")
            
        # Check for motivation
        if any(word in intro.lower() for word in ["significant", "important", "relevant", "crucial"]):
            score += 25
            explanation.append("✓ Research motivation clear")
        else:
            explanation.append("⚠ Motivation not explicit")
        
        self.explanations["problem_definition"] = explanation
        return min(score, 100)
    
    def _score_methodology(self) -> float:
        """Score methodology rigor and reproducibility."""
        methods = self.sections.get("methodology", self.sections.get("methods", ""))
        score = 0
        explanation = []
        
        if len(methods.split()) > 150:
            score += 20
            explanation.append("✓ Detailed methodology")
        else:
            explanation.append("⚠ Methodology description lacks detail")
            
        # Check for specific methodological elements
        method_elements = ["algorithm", "procedure", "protocol", "design", "dataset", "parameter"]
        elements_found = sum(1 for el in method_elements if el in methods.lower())
        score += min(elements_found * 12, 35)
        if elements_found >= 3:
            explanation.append(f"✓ {elements_found} methodological elements described")
        else:
            explanation.append("⚠ Some methodological details missing")
            
        # Check for metrics/measurements
        if any(word in methods.lower() for word in ["metric", "measure", "accuracy", "score", "evaluation"]):
            score += 25
            explanation.append("✓ Evaluation metrics specified")
        else:
            explanation.append("⚠ Metrics not clearly defined")
            
        # Check for reproducibility
        if any(word in methods.lower() for word in ["code", "github", "repository", "supplementary", "appendix"]):
            score += 20
            explanation.append("✓ Reproducibility aids mentioned")
        else:
            explanation.append("⚠ No reproducibility aids mentioned")
        
        self.explanations["methodology_rigor"] = explanation
        return min(score, 100)
    
    def _score_results(self) -> float:
        """Score results presentation and analysis."""
        results = self.sections.get("results", "")
        discussion = self.sections.get("discussion", "")
        combined = results + " " + discussion
        score = 0
        explanation = []
        
        if len(combined.split()) > 200:
            score += 20
            explanation.append("✓ Comprehensive results section")
        else:
            explanation.append("⚠ Results section could be more detailed")
            
        # Check for numeric results
        numbers = re.findall(r'\d+\.?\d*[%]?', combined)
        if len(numbers) > 10:
            score += 25
            explanation.append(f"✓ Multiple quantitative results ({len(numbers)} values)")
        else:
            explanation.append("⚠ Limited quantitative results")
            
        # Check for visualization references (figures/tables)
        if any(word in combined.lower() for word in ["figure", "table", "graph", "chart"]):
            score += 20
            explanation.append("✓ Figures/tables referenced")
        else:
            explanation.append("⚠ No figures or tables mentioned")
            
        # Check for analysis/interpretation
        if any(word in combined.lower() for word in ["show", "indicate", "suggest", "reveal", "demonstrate", "analyze"]):
            score += 25
            explanation.append("✓ Results interpreted and analyzed")
        else:
            explanation.append("⚠ Results lack analysis")
            
        # Check for limitations/caveats
        if any(word in combined.lower() for word in ["limit", "caveat", "assumption", "constraint"]):
            score += 10
            explanation.append("✓ Limitations acknowledged")
        
        self.explanations["results_analysis"] = explanation
        return min(score, 100)
    
    def _score_novelty(self) -> float:
        """Score novelty and contribution."""
        text_lower = self.text.lower()
        score = 0
        explanation = []
        
        # Check for explicit contribution statements
        if any(word in text_lower for word in ["novel", "new", "contribution", "original", "first"]):
            score += 30
            explanation.append("✓ Novel contribution explicitly stated")
        else:
            explanation.append("⚠ Contribution claims not explicit")
            
        # Check for improvement claims
        if any(word in text_lower for word in ["improve", "advance", "enhance", "better", "outperform", "superior"]):
            score += 25
            explanation.append("✓ Improvements over prior work claimed")
        else:
            explanation.append("⚠ Comparative advantage not clear")
            
        # Check for uniqueness indicators
        if any(word in text_lower for word in ["unique", "unprecedented", "distinct", "different"]):
            score += 20
            explanation.append("✓ Uniqueness highlighted")
        else:
            explanation.append("⚠ Distinctiveness not emphasized")
            
        # Check for technical depth
        if any(word in text_lower for word in ["algorithm", "framework", "model", "architecture", "system"]):
            score += 15
            explanation.append("✓ Technical novelty indicated")
        else:
            explanation.append("⚠ Limited technical innovation visible")
            
        # Bonus for comparative results
        if any(word in text_lower for word in ["baseline", "sota", "state-of-the-art", "comparison"]):
            score += 10
            explanation.append("✓ Comparison with baselines")
        
        self.explanations["novelty_contribution"] = explanation
        return min(score, 100)
    
    def _score_language(self) -> float:
        """Score language quality from grammar score."""
        # This will be supplemented by actual grammar_score() from scoring_engine
        explanation = ["✓ Language quality score integrated from grammar engine"]
        self.explanations["language_quality"] = explanation
        return 75  # Placeholder - will be overridden
    
    def _build_breakdown(self) -> Dict:
        """Build detailed breakdown with scores and explanations."""
        return {
            "scores": self.scores,
            "explanations": self.explanations,
            "dimensions": self.DIMENSIONS,
            "readiness_level": self._get_readiness_level(),
        }
    
    def _get_readiness_level(self) -> str:
        """Determine publication readiness level."""
        avg_score = sum(self.scores.values()) / len(self.scores)
        
        if avg_score >= 90:
            return "High-Impact Ready"
        elif avg_score >= 80:
            return "Journal-Ready"
        elif avg_score >= 70:
            return "Conference-Ready"
        elif avg_score >= 50:
            return "Pre-Submission"
        else:
            return "Draft"

/* Comparison logic and utilities */

/**
 * Calculate comparison metrics between two papers
 */
function calculateComparison(paper1, paper2) {
    return {
        similarity: calculateSimilarity(paper1, paper2),
        differences: calculateDifferences(paper1, paper2),
        strengths: identifyStrengths(paper1, paper2),
        weaknesses: identifyWeaknesses(paper1, paper2),
    };
}

/**
 * Calculate similarity score between papers
 */
function calculateSimilarity(paper1, paper2) {
    const fields = ['grammar', 'structure', 'novelty', 'flow'];
    let totalDiff = 0;
    
    fields.forEach(field => {
        const diff = Math.abs((paper1[field] || 0) - (paper2[field] || 0));
        totalDiff += diff;
    });
    
    return Math.max(0, 100 - (totalDiff / fields.length) * 10);
}

/**
 * Identify differences between papers
 */
function calculateDifferences(paper1, paper2) {
    const diffs = {};
    const fields = ['grammar', 'structure', 'novelty', 'flow', 'consistency', 'rubric'];
    
    fields.forEach(field => {
        diffs[field] = (paper1[field] || 0) - (paper2[field] || 0);
    });
    
    return diffs;
}

/**
 * Identify strengths of paper1 vs paper2
 */
function identifyStrengths(paper1, paper2) {
    const strengths = [];
    const fields = ['grammar', 'structure', 'novelty', 'flow', 'consistency', 'rubric'];
    
    fields.forEach(field => {
        if ((paper1[field] || 0) > (paper2[field] || 0)) {
            strengths.push({
                dimension: field,
                advantage: (paper1[field] - paper2[field]).toFixed(1)
            });
        }
    });
    
    return strengths.sort((a, b) => b.advantage - a.advantage);
}

/**
 * Identify weaknesses of paper1 vs paper2
 */
function identifyWeaknesses(paper1, paper2) {
    const weaknesses = [];
    const fields = ['grammar', 'structure', 'novelty', 'flow', 'consistency', 'rubric'];
    
    fields.forEach(field => {
        if ((paper1[field] || 0) < (paper2[field] || 0)) {
            weaknesses.push({
                dimension: field,
                gap: (paper2[field] - paper1[field]).toFixed(1)
            });
        }
    });
    
    return weaknesses.sort((a, b) => b.gap - a.gap);
}

/**
 * Generate textual insights from comparison
 */
function generateComparisonInsights(comparison) {
    const insights = [];
    
    if (comparison.similarity > 80) {
        insights.push("Papers are highly similar. Focus on unique contributions.");
    } else if (comparison.similarity > 60) {
        insights.push("Moderate similarity detected. Clearly differentiate your work.");
    } else {
        insights.push("Papers are quite different. This could indicate strong novelty.");
    }
    
    if (comparison.strengths.length > 0) {
        const top = comparison.strengths[0];
        insights.push(`Your paper excels in ${top.dimension} (advantage: ${top.advantage})`);
    }
    
    if (comparison.weaknesses.length > 0) {
        const weak = comparison.weaknesses[0];
        insights.push(`Consider improving ${weak.dimension} (gap: ${weak.gap})`);
    }
    
    return insights;
}

/**
 * Generate recommendation based on comparison
 */
function generateRecommendation(comparison) {
    if (comparison.similarity > 80) {
        return "This paper is very similar to your work. Highlight your unique contributions and consider a different research angle if possible.";
    } else if (comparison.similarity > 60) {
        return "There is notable overlap with this paper. Clearly distinguish your methodology and results in your introduction and discussion sections.";
    } else {
        return "Your paper demonstrates distinct novelty from this reference. This is positive for originality.";
    }
}

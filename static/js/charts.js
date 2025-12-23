/* Chart.js utilities for rendering academic visualizations */

/**
 * Initialize all charts on the dashboard
 */
function initializeCharts() {
    console.log('Charts initialization module loaded');
    // Charts are initialized inline in dashboard.html
}

/**
 * Create a color for score-based visualization
 */
function getColorForScore(score) {
    if (score >= 85) return '#10b981'; // emerald
    if (score >= 70) return '#3b82f6'; // blue
    if (score >= 50) return '#f59e0b'; // amber
    return '#ef4444'; // red
}

/**
 * Format data for radar chart
 */
function formatRadarData(dimensions) {
    return {
        labels: Object.keys(dimensions),
        values: Object.values(dimensions)
    };
}

/**
 * Create gradient for charts
 */
function createGradient(ctx, color) {
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, color + '40');
    gradient.addColorStop(1, color + '10');
    return gradient;
}

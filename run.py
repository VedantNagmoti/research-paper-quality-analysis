#!/usr/bin/env python
"""
Startup script for the Research Paper Quality Analysis System
Runs the Flask application with proper configuration
"""

import os
import sys

# Ensure we're in the right directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Import and run Flask app
try:
    from app_flask import app
    
    print("\n" + "="*70)
    print("🚀 RESEARCH PAPER QUALITY ANALYSIS SYSTEM")
    print("="*70)
    print("\n✅ Flask application starting...")
    print("📍 URL: http://localhost:5000")
    print("📍 Upload page: http://localhost:5000/")
    print("📍 Dashboard: http://localhost:5000/dashboard")
    print("📍 Comparison: http://localhost:5000/compare")
    print("\n💡 Tip: Press Ctrl+C to stop the server")
    print("="*70 + "\n")
    
    # Run the Flask app
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=True
    )
    
except Exception as e:
    print(f"\n❌ Error starting application: {e}")
    print("\nMake sure all dependencies are installed:")
    print("  pip install -r requirements.txt")
    print("  python -m spacy download en_core_web_sm")
    sys.exit(1)

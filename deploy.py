#!/usr/bin/env python3
"""
Deployment script for Marketing Intelligence Dashboard
This script helps prepare the dashboard for deployment on various platforms.
"""

import os
import subprocess
import sys

def check_requirements():
    """Check if all required packages are installed"""
    try:
        import streamlit
        import pandas
        import plotly
        import numpy
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def run_dashboard():
    """Run the dashboard locally"""
    if not check_requirements():
        return False
    
    print("🚀 Starting Marketing Intelligence Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:8501")
    print("🛑 Press Ctrl+C to stop the dashboard")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "marketing_dashboard.py"])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped")
        return True
    except Exception as e:
        print(f"❌ Error running dashboard: {e}")
        return False

def main():
    """Main function"""
    print("📊 Marketing Intelligence Dashboard Deployment Helper")
    print("=" * 50)
    
    if len(sys.argv) > 1 and sys.argv[1] == "run":
        run_dashboard()
    else:
        print("Usage:")
        print("  python deploy.py run    - Run the dashboard locally")
        print("  streamlit run marketing_dashboard.py  - Alternative way to run")
        print("\nFor deployment to Streamlit Cloud:")
        print("1. Push your code to GitHub")
        print("2. Go to https://share.streamlit.io")
        print("3. Connect your GitHub repository")
        print("4. Deploy!")

if __name__ == "__main__":
    main()

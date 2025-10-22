"""
Simple script to start the Movie RAG Chatbot
"""
import subprocess
import sys
import os

def main():
    print("🎬 Starting Movie RAG Chatbot...")
    print("=" * 40)
    
    # Set environment variable to skip email prompt
    os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    try:
        # Run Streamlit with specific configuration
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "ui/streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false",
            "--server.headless", "true"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")

if __name__ == "__main__":
    main()

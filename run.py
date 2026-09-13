"""
CrimeIQ — Platform Launcher
Run: python run.py
"""
import sys
import os

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crimeiq", "backend")
sys.path.insert(0, backend_dir)

from app import app, load_data

if __name__ == "__main__":
    print("\n" + "=" * 56)
    print("  🚔  CrimeIQ — Law Enforcement Analytics Platform")
    print("=" * 56 + "\n")
    load_data()
    print("\n🌐 Dashboard & API: http://localhost:5000/")
    print("   Open in your browser to access the dashboard.\n")
    app.run(debug=True, port=5000, host="0.0.0.0")

"""
AI-Powered Job Application Assistant
🚀 MAIN RUNNER — Run this file to start everything!
"""

from job_fetcher import main as fetch_and_match

print("""
╔══════════════════════════════════════════════════════╗
║     🤖 AI JOB APPLICATION ASSISTANT                  ║
║     AI Unnathi Fellowship Project                     ║
╚══════════════════════════════════════════════════════╝
""")

# Step 1: Fetch jobs and match with resume
results = fetch_and_match()

print("""
╔══════════════════════════════════════════════════════╗
║  ✅ ALL DONE!                                         ║
║                                                       ║
║  📁 Check: job_results_*.json (full data)            ║
╚══════════════════════════════════════════════════════╝
""")
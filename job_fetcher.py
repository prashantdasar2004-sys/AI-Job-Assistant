"""
AI-Powered Job Application Assistant
Fetch jobs from SerpAPI and match with resume using Groq AI
"""

import requests
import json
import os
import urllib3
from datetime import datetime
from dotenv import load_dotenv

# Disable SSL warnings
urllib3.disable_warnings()

# Load environment variables
load_dotenv()

# ============================================================
# CONFIGURATION
# ============================================================

SERP_API_KEY = os.getenv("SERP_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Your resume
MY_RESUME = """
Name: Prashant Dasar
Skills: Python basics, AI tools, n8n automation, API integration, Workflow automation
Education: B.Tech Computer Science, 2026
Experience: AI Unnathi Fellowship Internship - 2025
Projects: AI Job Assistant, AI News Summarizer using n8n and Gemini
Certifications: AI Unnathi Fellowship Certificate
Looking for: AI/ML internship or entry-level role in Bengaluru
"""

# Job search settings
JOB_QUERY = "AI ML internship fresher"
JOB_LOCATION = "Bengaluru, Karnataka, India"
NUM_JOBS = 10


# ============================================================
# STEP 1: Fetch Jobs from SerpAPI
# ============================================================
def fetch_jobs():
    print("Fetching jobs from Google Jobs via SerpAPI...")

    if not SERP_API_KEY:
        print("❌ Missing SERP_API_KEY")
        return []

    url = "https://serpapi.com/search"
    params = {
        "engine": "google_jobs",
        "q": JOB_QUERY,
        "location": JOB_LOCATION,
        "api_key": SERP_API_KEY,
        "num": NUM_JOBS
    }

    try:
        response = requests.get(url, params=params, verify=False, timeout=30)
        data = response.json()
    except Exception as e:
        print("Error fetching jobs:", e)
        return []

    jobs = []
    for job in data.get("jobs_results", []):
        jobs.append({
            "title": job.get("title", "N/A"),
            "company": job.get("company_name", "N/A"),
            "location": job.get("location", "N/A"),
            "description": job.get("description", "N/A")[:1000],
            "apply_link": job.get("related_links", [{}])[0].get("link", "N/A"),
            "posted": job.get("detected_extensions", {}).get("posted_at", "N/A")
        })

    print(f"Found {len(jobs)} jobs!")
    return jobs


# ============================================================
# STEP 2: Match Jobs with Resume using Groq AI
# ============================================================
def match_job_with_resume(job):
    print(f"Analyzing: {job['title']} at {job['company']}...")

    if not GROQ_API_KEY:
        print("❌ Missing GROQ_API_KEY")
        return default_response("Missing API Key")

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
You are a professional career advisor.

Analyze how well this candidate matches the job.

RESUME:
{MY_RESUME}

JOB TITLE: {job['title']}
COMPANY: {job['company']}
DESCRIPTION: {job['description']}

Return ONLY JSON:
{{
  "match_score": number,
  "match_reason": "short explanation",
  "missing_skills": "comma separated skills",
  "cover_letter": "3 paragraph short cover letter"
}}
"""

    body = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }

    try:
        response = requests.post(url, headers=headers, json=body, timeout=30)
        result = response.json()
    except Exception as e:
        print("Request failed:", e)
        return default_response("Request failed")

    if "error" in result:
        print("API Error:", result["error"]["message"])
        return default_response("API error")

    try:
        text = result["choices"][0]["message"]["content"]
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception:
        print("Parsing failed:", result)
        return default_response("Parsing failed")


def default_response(reason):
    return {
        "match_score": 0,
        "match_reason": reason,
        "missing_skills": "N/A",
        "cover_letter": "N/A"
    }


# ============================================================
# STEP 3: Save Results (FIXED HERE ✅)
# ============================================================
def save_results(results):
    filename = "job_results.json"   # ✅ FIXED (no more multiple files)

    with open(filename, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nResults saved to {filename}")
    return filename


# ============================================================
# STEP 4: Print Summary
# ============================================================
def print_summary(results):
    print("\n" + "=" * 60)
    print("JOB MATCH SUMMARY")
    print("=" * 60)

    sorted_jobs = sorted(results, key=lambda x: x.get("match_score", 0), reverse=True)

    for i, job in enumerate(sorted_jobs, 1):
        score = job.get("match_score", 0)
        level = "HIGH" if score >= 70 else "MEDIUM" if score >= 40 else "LOW"

        print(f"\n{i}. [{level}] [{score}% Match] {job['title']} @ {job['company']}")
        print(f"   Location: {job['location']}")
        print(f"   Reason: {job.get('match_reason', 'N/A')}")
        print(f"   Missing: {job.get('missing_skills', 'N/A')}")
        print(f"   Link: {job.get('apply_link', 'N/A')}")


# ============================================================
# MAIN
# ============================================================
def main():
    print("\n🤖 AI JOB APPLICATION ASSISTANT")
    print("=" * 60)

    jobs = fetch_jobs()

    if not jobs:
        print("❌ No jobs found")
        return

    results = []

    for job in jobs:
        match_data = match_job_with_resume(job)
        combined = {**job, **match_data}
        results.append(combined)

    save_results(results)
    print_summary(results)

    print("\n✅ Done!")


if __name__ == "__main__":
    main()
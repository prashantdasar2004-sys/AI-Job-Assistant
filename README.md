# 🤖 AI-Powered Job Application Assistant
### AI Unnathi Fellowship Project

---

## 📁 Project Structure

```
job_assistant/
├── run.py              ← 🚀 RUN THIS FILE to start everything
├── job_fetcher.py      ← Fetches jobs + AI matching with Gemini
├── email_sender.py     ← Sends beautiful HTML email digest
├── requirements.txt    ← Python packages needed
└── README.md           ← This guide
```

---

## ⚙️ SETUP GUIDE (Step by Step)

### STEP 1 — Install Python
- Download Python from: https://python.org/downloads
- Make sure to check ✅ "Add Python to PATH" during install
- Verify: open terminal and type `python --version`

---

### STEP 2 — Install Required Packages

Open terminal/command prompt in your project folder and run:

```bash
pip install -r requirements.txt
```

---

### STEP 3 — Get Your FREE API Keys

#### 🔑 A) SerpAPI Key (for job fetching)
1. Go to: https://serpapi.com
2. Click "Sign Up" — free plan gives 100 searches/month
3. After login, go to Dashboard → copy your API Key
4. Paste it in `job_fetcher.py` → `SERP_API_KEY = "paste_here"`

#### 🔑 B) Gemini AI Key (for resume matching)
1. Go to: https://aistudio.google.com
2. Sign in with Google account
3. Click "Get API Key" → "Create API Key"
4. Copy the key
5. Paste it in `job_fetcher.py` → `GEMINI_API_KEY = "paste_here"`

#### 🔑 C) Gmail App Password (for sending email)
> ⚠️ You need a Gmail App Password — NOT your regular password!

1. Go to: https://myaccount.google.com
2. Click "Security" → scroll to "2-Step Verification" → Enable it
3. Then go back to Security → scroll to "App passwords"
4. Select app: "Mail" → Select device: "Other" → type "JobBot"
5. Click "Generate" → copy the 16-character password
6. Paste in `email_sender.py`:
   - `SENDER_EMAIL = "your_gmail@gmail.com"`
   - `SENDER_PASSWORD = "xxxx xxxx xxxx xxxx"` (the 16-char password)
   - `RECEIVER_EMAIL = "your_gmail@gmail.com"` (same or different email)

---

### STEP 4 — Edit Your Resume

Open `job_fetcher.py` and find `MY_RESUME` section:

```python
MY_RESUME = """
Name: Your Name
Skills: Python, Machine Learning, Data Analysis...
Education: B.Tech Computer Science, 2025
...
"""
```

Replace with YOUR actual skills and experience!

---

### STEP 5 — Customize Job Search (Optional)

In `job_fetcher.py`, edit these lines:

```python
JOB_QUERY = "AI ML internship fresher"      # Change job type
JOB_LOCATION = "Bengaluru, Karnataka, India" # Change city
NUM_JOBS = 10                                 # How many jobs to scan
```

---

### STEP 6 — RUN THE PROJECT! 🚀

```bash
python run.py
```

That's it! The assistant will:
1. ✅ Fetch 10 job listings from Google Jobs
2. ✅ Match each job with your resume using Gemini AI
3. ✅ Score each job (0-100%)
4. ✅ Generate cover letters for top matches
5. ✅ Send you a beautiful email digest
6. ✅ Save results to a JSON file

---

## 📊 Output Files

| File | What it contains |
|------|-----------------|
| `job_results_DATE.json` | All jobs with match scores + cover letters |
| `email_preview.html` | Open in browser to preview the email |

---

## 🔁 Run Automatically Every Day (Optional)

### Windows (Task Scheduler):
1. Open Task Scheduler
2. Create Basic Task → name it "Job Bot"
3. Trigger: Daily at 8:00 AM
4. Action: Start Program → `python` → Arguments: `run.py`

### Mac/Linux (Cron):
```bash
# Open cron editor
crontab -e

# Add this line (runs at 8am every day)
0 8 * * * cd /path/to/job_assistant && python run.py
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run `pip install requests` |
| `Invalid API Key` | Double-check keys in job_fetcher.py |
| `Email failed` | Use App Password, not Gmail password |
| `No jobs found` | Try different JOB_QUERY keywords |
| `JSON parse error` | Gemini free tier is slow, just re-run |

---

## 💡 How to Explain This in Your Presentation

**Problem:** Job hunting is time-consuming. Students spend hours searching daily.

**Solution:** Automated AI pipeline that:
- Fetches 10+ jobs every morning
- Scores each job against your resume using AI
- Generates personalized cover letters
- Delivers a clean email digest

**Tech Stack:**
- Python (core language)
- SerpAPI (Google Jobs data)
- Gemini AI (resume matching + NLP)
- Gmail SMTP (automated emails)

**Impact:** Saves 1-2 hours of job searching daily

---

## 🔗 Resources Used
- SerpAPI Docs: https://serpapi.com/google-jobs-api
- Gemini API Docs: https://ai.google.dev/docs
- Gmail SMTP: https://support.google.com/mail/answer/185833

---

*Built for AI Unnathi Fellowship Internship 🚀*

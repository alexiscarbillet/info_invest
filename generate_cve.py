import os
import datetime
import requests
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 1. Fetch Recent CVEs from NIST (last 7 days)
def get_recent_cves():
    end_date = datetime.datetime.now()
    start_date = end_date - datetime.timedelta(days=7)
    
    # NIST API format: YYYY-MM-DDTHH:MM:SS
    start_str = start_date.strftime("%Y-%m-%dT00:00:00")
    end_str = end_date.strftime("%Y-%m-%dT00:00:00")
    
    url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?pubStartDate={start_str}&pubEndDate={end_str}"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        return data.get("vulnerabilities", [])
    except:
        return []

# 2. Load History
history_path = "cve_history.txt"
if not os.path.exists(history_path):
    with open(history_path, "w") as f: f.write("CVE History Log:\n")
with open(history_path, "r") as f:
    history_content = f.read()

# 3. Get raw data and prepare prompt
recent_data = get_recent_cves()
cve_context = str(recent_data[:5]) # Send top 5 recent ones to Gemini for selection

prompt = f"""
You are a Senior Security Researcher. Your goal is to explain a CVE in a way that is educational and descriptive.

CONTEXT FROM NIST (Last 7 days):
{cve_context}

HISTORY OF PREVIOUSLY DISCUSSED CVEs:
{history_content}

INSTRUCTIONS:
1. If the NIST context contains a NEW CVE (not in history), pick the most interesting one (Cloud, CNCF, Python, or DB preferred).
2. If no new CVEs are found or the list is empty, pick a famous "Past CVE" (like Log4Shell, Heartbleed, etc.) that hasn't been covered.
3. Write a deep dive: 
   - What is the vulnerability? 
   - How is it exploited (technically)?
   - What is the remediation?
4. Format in Markdown.
5. Start with: "CVE_ID: [ID]"
"""

# 4. Generate and Save
response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
raw_text = response.text

lines = raw_text.strip().split('\n')
cve_id = [l for l in lines if "CVE_ID:" in l][0].replace("CVE_ID:", "").strip()
report_body = "\n".join([l for l in lines if "CVE_ID:" not in l])

with open(history_path, "a") as f:
    f.write(f"- {cve_id} (Sent: {datetime.date.today()})\n")

with open("cve_report.md", "w") as f:
    f.write(report_body)

print(f"Generated report for {cve_id}")
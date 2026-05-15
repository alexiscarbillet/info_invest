import os
import datetime
import requests
import json
from google import genai

# Configuration
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
HISTORY_PATH = "cve_history.txt"
REPORT_PATH = "cve_report.md"

# 1. Fetch and Clean Context from NIST
def get_clean_cve_context():
    end_date = datetime.datetime.now()
    start_date = end_date - datetime.timedelta(days=7)
    
    # NIST 2.0 API uses precise ISO format
    start_str = start_date.strftime("%Y-%m-%dT00:00:00.000")
    end_str = end_date.strftime("%Y-%m-%dT23:59:59.999")
    
    # resultsPerPage=10 keeps the response small and fast
    url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?pubStartDate={start_str}&pubEndDate={end_str}&resultsPerPage=10"
    
    try:
        # Added headers as NIST can be strict with automated requests
        headers = {'User-Agent': 'GithubAction-CVE-Bot'}
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()
        vulnerabilities = data.get("vulnerabilities", [])
        
        # Extract ONLY what Gemini needs to make a decision
        clean_context = ""
        for item in vulnerabilities:
            cve = item.get('cve', {})
            cve_id = cve.get('id', 'Unknown ID')
            # Get English description
            descriptions = cve.get('descriptions', [])
            desc_text = next((d['value'] for d in descriptions if d['lang'] == 'en'), "No description available.")
            clean_context += f"ID: {cve_id}\nDESC: {desc_text[:300]}...\n---\n"
            
        return clean_context if clean_context else "No new CVEs found in NIST for the last 7 days."
    except Exception as e:
        print(f"NIST API Fetch failed: {e}")
        return "NIST API unavailable. Please select a significant historical CVE."

# 2. Load History
if not os.path.exists(HISTORY_PATH):
    with open(HISTORY_PATH, "w") as f: f.write("CVE History Log:\n")
with open(HISTORY_PATH, "r") as f:
    history_content = f.read()

# 3. Prepare Prompt
cve_summary = get_clean_cve_context()

prompt = f"""
You are a Senior Security Researcher.
CONTEXT FROM NIST (Last 7 days):
{cve_summary}

HISTORY OF PREVIOUSLY DISCUSSED CVEs:
{history_content}

INSTRUCTIONS:
1. Pick one NEW CVE from the context above that isn't in the history.
2. If no new interesting ones exist, pick a major historical CVE (like Log4Shell).
3. Provide a deep-dive technical explanation.
4. Format: Start with 'CVE_ID: [The ID]'. Then write the rest of the report in Markdown.
"""

# 4. Generate and Defensive Parsing
response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
raw_text = response.text
lines = raw_text.strip().split('\n')

# Find the CVE_ID line without crashing
cve_id_line = next((l for l in lines if "CVE_ID" in l.upper()), None)

if cve_id_line:
    # Safely extract ID by removing common formatting the AI might add
    cve_id = cve_id_line.replace("CVE_ID:", "").replace("CVE_ID", "").replace("*", "").strip()
    # Remove that header line from the actual blog body
    report_body = "\n".join([l for l in lines if l != cve_id_line]).strip()
else:
    cve_id = f"Historical-Update-{datetime.date.today()}"
    report_body = raw_text

# 5. Save Results
with open(HISTORY_PATH, "a") as f:
    f.write(f"- {cve_id} (Processed: {datetime.date.today()})\n")

with open(REPORT_PATH, "w") as f:
    f.write(report_body)

print(f"Successfully generated report for: {cve_id}")
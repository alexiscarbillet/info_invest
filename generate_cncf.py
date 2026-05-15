import os
import datetime
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
today = datetime.date.today().strftime("%Y-%m-%d")

# 1. Load CNCF History
history_path = "cncf_history.txt"
if not os.path.exists(history_path):
    with open(history_path, "w") as f: 
        f.write("CNCF History Log (Project | Last Sent Date):\n")

with open(history_path, "r") as f:
    history_content = f.read()

# 2. Craft the Prompt
prompt = f"""
Today's Date: {today}
You are a Cloud Native expert. Write a detailed technical newsletter about ONE CNCF project (Graduated, Incubating, or Sandbox).

HISTORY & CONSTRAINTS:
{history_content}

RULES:
1. Do NOT reuse a project if it appears in the history from the last 6 months.
2. Focus on: What the project does, its architecture, and SPECIFIC updates from the LAST 6 MONTHS.
3. Format in Markdown.
4. IMPORTANT: The very first line MUST be: PROJECT_NAME: [Name]
"""

# 3. Generate Content
response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
raw_text = response.text
lines = raw_text.strip().split('\n')

# 4. Defensive Extraction
# This looks for the line regardless of bolding or casing
proj_line = next((l for l in lines if "PROJECT_NAME" in l.upper()), None)

if proj_line:
    # Remove the prefix, bolding, and extra spaces
    project_name = proj_line.replace("PROJECT_NAME:", "").replace("PROJECT_NAME", "").replace("*", "").strip()
    # Filter out the header line from the final body
    report_body = "\n".join([l for l in lines if l != proj_line]).strip()
else:
    # Fallback if the AI ignores the format
    project_name = "Cloud Native Update"
    report_body = raw_text

# 5. Update History & Save File
with open(history_path, "a") as f:
    f.write(f"- {project_name} | {today}\n")

with open("cncf_report.md", "w") as f:
    f.write(report_body)

print(f"Generated report for {project_name}")
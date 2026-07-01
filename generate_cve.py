import os
import datetime
import requests
import json
from google import genai

# Configuration
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
HISTORY_PATH = "cve_history.txt"
REPORT_PATH = "cve_report.md"

# 2. Load History
if not os.path.exists(HISTORY_PATH):
    with open(HISTORY_PATH, "w") as f: f.write("CVE History Log:\n")
with open(HISTORY_PATH, "r") as f:
    history_content = f.read()

prompt = f"""
You are an elite Principal Penetration Tester and Red Team Architect. 

HISTORY OF PREVIOUSLY DISCUSSED TOOLS & EXPLOITS:
{history_content}

TARGET FOCUS AREA:
[Insert specific tool, framework, or technique here, e.g., "Metasploit Meterpreter payloads", "Burp Suite Turbo Intruder for race conditions", "Nmap NSE script customization", or "Mimikatz for pass-the-hash attacks"]

YOUR TASK:
1. First, invent a realistic, highly technical penetration testing scenario or simulated red team engagement where the choice or configuration of the TARGET FOCUS AREA is critical to successfully breaching or securing the environment.
   - It must be distinct from topics in the history log.
   - It should highlight deep technical barriers (e.g., EDR evasion, restricted network pivoting, WAF bypass, or rate-limiting).

2. Provide a deep-dive architectural and operational analysis of the TARGET FOCUS AREA within this scenario.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "PENTEST_ID: [Short-Unique-Name]" (e.g., PENTEST_ID: Tool-DeepDive-Metasploit-Evasion). No asterisks on this line.
- On the second line, provide the scenario description format: "SCENARIO: [1-2 sentences describing the specific target environment and the attack vector]"
- Below that, provide the full structural Markdown report using the following sections:
  
  ## Executive Summary
  A brief overview of the penetration testing scenario, the objective, and why this specific tool or technique is pivotal to the assessment.
  
  ## Deep Dive: Operational Mechanics of [Name of Target Focus Area]
  Technical explanation of exactly how this tool/technique interacts with the target system, memory, or network protocols during the exploit phase.
  
  ## Attack vs. Defense Matrix
  A detailed breakdown (ideally using a Markdown table) comparing the Offensive Capability (how the tool executes) against the Defensive Countermeasures (how a Blue Team detects or mitigates it via EDR, SIEM, or hardening).
  
  ## Production Playbook (When to Deploy vs. Alternatives)
  Concrete examples of target environments where this specific tool excels, and specific anti-patterns or hardened conditions where a pentester should switch to a different tool or custom script.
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
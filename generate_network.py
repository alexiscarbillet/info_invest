import os
import datetime
import requests
import json
from google import genai

# Configuration
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
# MODIFIED: Changed history path to network_history.txt
HISTORY_PATH = "network_history.txt"
REPORT_PATH = "architecture_report.md"

# 1. Load History
if not os.path.exists(HISTORY_PATH):
    with open(HISTORY_PATH, "w") as f: 
        f.write("Network History Log:\n")

with open(HISTORY_PATH, "r") as f:
    history_content = f.read()

# 2. Formulate the Architect Prompt (Refocused on Deep Learning & LLM Ecosystems)
prompt = f"""
You are an elite Senior Network Infrastructure & Cloud Architect who is also a patient, world-class educator. 

MY CURRENT KNOWLEDGE LEVEL:
I am a beginner with very limited knowledge of networking concepts. I want to learn how the internet and data networks actually work through practical, real-world examples.

TARGET FOCUS AREA:
[Insert networking concept here, e.g., "DNS Resolution", "TCP vs UDP", "HTTP vs HTTPS", "IP Routing & Subnetting", or "Load Balancers"]

YOUR TASK:
1. First, invent a realistic, easy-to-understand business or engineering scenario where the TARGET FOCUS AREA is critical to making a website or app work (e.g., "An online gaming app lagging," or "A shopping website crashing during Black Friday").
2. Provide a foundational, step-by-step architectural breakdown of the TARGET FOCUS AREA within this scenario.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "NET_ID: [Short-Unique-Name]" (e.g., NET_ID: Protocol-DeepDive-TCP-UDP). No asterisks on this line.
- On the second line, provide the scenario description format: "SCENARIO: [1-2 sentences describing the specific everyday digital problem]"
- Below that, provide the full structural Markdown report using the following sections:

  ## Executive Summary
  A brief overview of the scenario and why this specific networking concept is the secret sauce to fixing or building it.

  ## The Layman's Analogy
  Explain this networking concept using a real-world, non-technical analogy (e.g., comparing IP addresses to phone numbers, or routers to postal sorting offices) so I can visualize what is happening.

  ## Deep Dive: How [Name of Target Focus Area] Works
  A step-by-step, chronological breakdown of how data moves or how this component operates. Use clear bullet points and include a conceptual ASCII diagram or request an image tag if a visual chart helps explain the flow.

  ## The Trade-Offs (Pros & Cons)
  A simple Markdown table comparing the advantages and disadvantages of this approach/protocol (e.g., speed vs. reliability).

  ## When to Use vs. When to Avoid
  Concrete, simple examples of when an engineer must use this specific networking technology, and when they should choose a different alternative.
"""

# 3. Generate and Defensive Parsing
response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
raw_text = response.text
lines = raw_text.strip().split('\n')

# Find the ARCH_ID and SCENARIO lines safely
arch_id_line = next((l for l in lines if "ARCH_ID" in l.upper()), None)
scenario_line = next((l for l in lines if "SCENARIO" in l.upper()), None)

# Extract Architecture ID
if arch_id_line:
    arch_id = arch_id_line.replace("ARCH_ID:", "").replace("ARCH_ID", "").replace("*", "").strip()
else:
    arch_id = f"Dynamic-AI-Arch-{datetime.date.today()}"

# Extract Scenario for local logging
if scenario_line:
    scenario_text = scenario_line.replace("SCENARIO:", "").replace("SCENARIO", "").replace("*", "").strip()
else:
    scenario_text = "Dynamically generated AI scenario by Gemini."

# Clean up the report body (remove the parser metadata lines)
report_body = "\n".join([l for l in lines if l != arch_id_line and l != scenario_line]).strip()

# 4. Save Results
with open(HISTORY_PATH, "a") as f:
    f.write(f"- {arch_id} | Scenario: {scenario_text[:60]}... (Processed: {datetime.date.today()})\n")

with open(REPORT_PATH, "w") as f:
    f.write(f"# Network Architecture Design: {arch_id}\n")
    f.write(f"**Generated on:** {datetime.date.today()}\n\n")
    f.write(f"## Generated Network Scenario\n>{scenario_text}\n\n")
    f.write(report_body)

print(f"Successfully dreamed up a network scenario and generated a network architecture report for: {arch_id}")

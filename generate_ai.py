import os
import datetime
import requests
import json
from google import genai

# Configuration
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
# MODIFIED: Changed history path to ai_history.txt
HISTORY_PATH = "ai_history.txt"
REPORT_PATH = "architecture_report.md"

# 1. Load History
if not os.path.exists(HISTORY_PATH):
    with open(HISTORY_PATH, "w") as f: 
        f.write("AI & Deep Learning History Log:\n")

with open(HISTORY_PATH, "r") as f:
    history_content = f.read()

# 2. Formulate the Architect Prompt (Refocused on Deep Learning & LLM Ecosystems)
prompt = f"""
You are an elite Senior AI Research & Deep Learning Architect. 

HISTORY OF PREVIOUSLY DISCUSSED AI ARCHITECTURE TOPICS:
{history_content}

TARGET FOCUS AREA:
[Insert specific component here, e.g., "AdamW vs. Adafactor optimizers", "HNSW vs. IVF-Flat vector indexing", "FlashAttention layers", or "Mixture of Experts (MoE) routing"]

YOUR TASK:
1. First, invent a realistic, highly technical business or engineering scenario where the choice of the TARGET FOCUS AREA is critical to the system's success or failure. 
   - It must be distinct from topics in the history log.
   - It should highlight deep engineering constraints (e.g., memory bottlenecks, convergence speed, latency, or scale).

2. Provide a deep-dive architectural analysis of the TARGET FOCUS AREA within this scenario.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "ARCH_ID: [Short-Unique-Name]" (e.g., ARCH_ID: Optimizer-DeepDive-AdamW). No asterisks on this line.
- On the second line, provide the scenario description format: "SCENARIO: [1-2 sentences describing the specific technical challenge]"
- Below that, provide the full structural Markdown report using the following sections:
  
  ## Executive Summary
  A brief overview of the scenario and why this specific technology choice is pivotal.
  
  ## Deep Dive: [Name of Target Focus Area]
  Technical explanation of how this component operates in the context of the architecture.
  
  ## Pros & Cons Matrix
  A detailed breakdown (ideally using a Markdown table or clear bullet points) of the advantages and disadvantages of this component/approach under these engineering constraints.
  
  ## Production Use Cases (When to Use vs. When to Avoid)
  Concrete examples of alternative scenarios where this specific technology excels, and specific anti-patterns or conditions where an architect should choose a different approach.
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
    f.write(f"# AI Architecture Design: {arch_id}\n")
    f.write(f"**Generated on:** {datetime.date.today()}\n\n")
    f.write(f"## Generated AI Scenario\n>{scenario_text}\n\n")
    f.write(report_body)

print(f"Successfully dreamed up an AI scenario and generated an AI architecture report for: {arch_id}")

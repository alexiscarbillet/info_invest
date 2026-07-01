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
You are an elite Senior Deep Learning and Infrastructure Architect.

HISTORY OF PREVIOUSLY DISCUSSED ARCHITECTURES:
{history_content}

TARGET FOCUS AREA:
[Insert specific model, layer type, or vector database technology here, e.g., "Transformer Cross-Attention layers", "Mamba/State Space Models (SSMs)", "Pinecone's storage-compute separation", "Milvus segment-based architecture", or "RoPE (Rotary Position Embeddings)"]

YOUR TASK:
Provide a highly detailed, foundational, and architectural deep dive into the TARGET FOCUS AREA. Focus heavily on how the technology mathematically or structurally operates internally, and the specific technical engineering reasons why it is selected in practice.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "TECH_ID: [Short-Unique-Name]" (e.g., TECH_ID: Layer-DeepDive-CrossAttention). No asterisks on this line.
- On the second line, provide a brief definition format: "DEFINITION: [1-2 sentences defining exactly what this component/technology is]"
- Below that, provide the full structural Markdown report using the following sections:

  ## Technical Overview & Core Purpose
  Explain exactly why this specific technology or layer was engineered. What fundamental limitation of previous architectures (e.g., quadratic memory scaling, statelessness, index rebuilding costs) does it solve?

  ## Deep Dive: Internal Mechanics & Architecture
  A highly technical, step-by-step breakdown of how this component works internally. Explain the mathematical or data-structure flow. Use ASCII diagrams or code snippets where helpful to illustrate how data moves through this specific layer or database engine.

  ## Primary Strengths & Architectural Advantages
  A detailed, technical list explaining the precise reasons why an architect would choose to implement this technology (e.g., hardware utilization, $O(1)$ lookup speeds, sub-quadratic sequence scaling).

  ## Operational Bottlenecks & Failure Modes
  Explain the hidden costs, hardware constraints, or architectural conditions under which this technology degrades, fails to perform efficiently, or causes significant engineering friction.

  ## Ideal Production Deployments (When to Choose)
  Concrete engineering scenarios where this specific model, layer, or database architecture is the perfect tool for the job.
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

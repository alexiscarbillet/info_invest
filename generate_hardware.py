import os
import datetime
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 1. Load History
history_path = "hardware_history.txt"
if not os.path.exists(history_path):
    with open(history_path, "w") as f: f.write("Hardware History Log:\n")
with open(history_path, "r") as f:
    history_content = f.read()

# 2. Craft the Prompt for a Newbie
prompt = f"""
You are a patient and expert Hardware Architect teaching a beginner. 
Write a weekly newsletter about a specific piece of computer hardware (GPU, CPU, RAM, SSD, or Motherboard).

HISTORY OF PREVIOUS TOPICS:
{history_content}

STRUCTURE:
1. THE TOPIC: Pick a specific modern component (e.g., NVIDIA RTX 50-series, AMD Ryzen 9000, or NVMe Gen5 SSDs).
2. THE "WHY": Explain why this is better than the previous generation in simple terms.
3. THE COMPARISON: Use a real-world analogy (e.g., comparing VRAM to a bigger toolbox).
4. USE CASES: Who should buy this? (A gamer? A video editor? An AI student?)
5. GLOSSARY: Explain 2-3 technical terms used in the article (e.g., what is a 'Teraflop' or 'Clock Speed'?).

Format in Markdown. Start with: "COMPONENT: [Name]"
"""

# 3. Generate and Save
response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
raw_text = response.text

lines = raw_text.strip().split('\n')
component_name = [l for l in lines if "COMPONENT:" in l][0].replace("COMPONENT:", "").strip()
report_body = "\n".join([l for l in lines if "COMPONENT:" not in l])

with open(history_path, "a") as f:
    f.write(f"- {component_name} ({datetime.date.today()})\n")

with open("hardware_report.md", "w") as f:
    f.write(report_body)

print(f"Generated hardware guide for {component_name}")
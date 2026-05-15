import os
import datetime
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 1. Load History
history_path = "electricity_history.txt"
if not os.path.exists(history_path):
    with open(history_path, "w") as f: f.write("Electricity History Log:\n")
with open(history_path, "r") as f:
    history_content = f.read()

# 2. Craft the Prompt
prompt = f"""
You are an expert Electrical Engineer teaching a beginner. 
Write a weekly newsletter about a concept in electricity or basic electronics.

HISTORY OF PREVIOUS TOPICS:
{history_content}

STRUCTURE:
1. THE COMPONENT/CONCEPT: Pick a specific topic (e.g., MOSFETs, Capacitors, Inductors, Logic Gates, or Voltage Regulators).
2. CHARACTERISTICS: Describe the technical properties in detail (e.g., capacitance, switching speed, voltage ratings) and what they mean.
3. THE COMPARISON: Compare this to a similar or previous generation component (e.g., Why use a Transistor instead of a Vacuum Tube? Why an SSD's NAND flash over a HDD's magnetic platter?).
4. REAL-WORLD EXAMPLE: Give a specific example of where this is found in modern hardware (e.g., "This component is what allows your Smartphone battery to not explode while fast-charging").

Format in Markdown. Start with: "TOPIC: [Name]"
"""

# 3. Generate and Save
response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
raw_text = response.text

lines = raw_text.strip().split('\n')
topic_name = [l for l in lines if "TOPIC:" in l][0].replace("TOPIC:", "").strip()
report_body = "\n".join([l for l in lines if "TOPIC:" not in l])

with open(history_path, "a") as f:
    f.write(f"- {topic_name} ({datetime.date.today()})\n")

with open("electricity_report.md", "w") as f:
    f.write(report_body)

print(f"Generated electricity guide for {topic_name}")
import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 1. Load History
history_path = "history.txt"
if not os.path.exists(history_path):
    with open(history_path, "w") as f:
        f.write("Newsletter History Log:\n")

with open(history_path, "r") as f:
    history_content = f.read()

# 2. Craft the Prompt
prompt = f"""
You are a Senior Cloud Solutions Architect. 
Write a technical deep-dive newsletter (Markdown format) about ONE specific service from AWS, GCP, or Azure.

PREVIOUSLY COVERED TOPICS (DO NOT REPEAT THESE):
{history_content}

REQUIREMENTS:
- Pick a provider (AWS, Azure, or GCP) that wasn't the very last one used.
- Focus on a specific product (e.g., AWS Lambda, GCP Cloud Run, Azure CosmosDB).
- Include: Use Cases, Pros/Cons, and a "Pro-Tip" section.
- Be descriptive and professional.
- Start your response with the line: "NEW_TOPIC: [Provider] [Service Name]"
"""

# 3. Generate Content
response = client.models.generate_content(
    model="gemini-3-flash-preview", 
    contents=prompt
)
raw_text = response.text

# 4. Process and Save
lines = raw_text.strip().split('\n')
# Extract the first line to update history
topic_line = [l for l in lines if "NEW_TOPIC:" in l][0]
clean_topic = topic_line.replace("NEW_TOPIC:", "").strip()

# Create the clean newsletter (remove the NEW_TOPIC line)
newsletter_body = "\n".join([l for l in lines if "NEW_TOPIC:" not in l])

# Append to history.txt
with open(history_path, "a") as f:
    f.write(f"- {clean_topic}\n")

# Save for the email action
with open("newsletter.md", "w") as f:
    f.write(newsletter_body)

print(f"Successfully generated: {clean_topic}")
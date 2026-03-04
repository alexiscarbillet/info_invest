import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# Function to safely read the last 2 entries of a history file
def get_recent_history(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            lines = f.readlines()
            return "".join(lines[-2:]) # Get the 2 most recent entries
    return "No history yet."

# Collect context from all your newsletters
cloud_h = get_recent_history("history.txt")
cncf_h = get_recent_history("cncf_history.txt")
cve_h  = get_recent_history("cve_history.txt")
hard_h = get_recent_history("hardware_history.txt")

prompt = f"""
You are a Senior Technical Mentor. Your job is to summarize a week of learning for a student.
Below are the topics covered this week across different newsletters:

CLOUD TOPICS: {cloud_h}
CNCF PROJECTS: {cncf_h}
SECURITY/CVEs: {cve_h}
HARDWARE: {hard_h}

TASK:
1. Provide a "Connecting the Dots" section: How do these topics relate? (e.g., How does the Hardware update affect the Cloud services?)
2. Create a "30-Second Executive Summary" of the week.
3. Top 3 Takeaways: What are the 3 most important things to remember from this week?

Format in clean Markdown for an email.
"""

response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)

with open("weekly_recap.md", "w") as f:
    f.write(response.text)
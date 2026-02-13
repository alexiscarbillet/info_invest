import os
from datetime import datetime
import google.generativeai as genai

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.0-flash')

today = datetime.now().strftime("%B %d, %Y")

prompt = f"""
Today is {today}. You are a Canadian news editor. 
Provide a concise daily briefing of the top 5 most important news stories in Canada for today.

Include:
1. **National Headlines**: Major political or social events
2. **Economy & Business**: Key moves

Format the output in clean Markdown with bold headers and brief summaries for each point. 
Do not use generic templates; provide specific facts from today's news.
"""

try:
    response = model.generate_content(prompt)
    with open('daily_canada_news.md', 'w') as f:
        f.write(response.text)
    print(f"Daily news generated for {today}")
except Exception as e:
    print(f"Error: {e}")
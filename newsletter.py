import os
import google.generativeai as genai

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-1.5-flash')

# 1. Read portfolio
with open('portfolio.txt', 'r') as f:
    portfolio = f.read().strip()

# 2. Craft the prompt
prompt = f"""
Write a professional but engaging weekly investment newsletter.
1. Summarize the US and Canadian market performance for the past 7 days (ending Feb 8, 2026).
2. Check for significant news or price moves for these stocks: {portfolio}.
3. Recommend 3 high-momentum stocks to watch next week.
Use Markdown formatting with bold headers and bullet points.
"""

# 3. Generate and Save
response = model.generate_content(prompt)
with open('weekly_newsletter.md', 'w') as f:
    f.write(response.text)
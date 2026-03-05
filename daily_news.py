import os
from datetime import datetime
from google import genai  # Correct import for the new SDK

# 1. Initialize the Client
# In the new SDK, the API key is passed directly to the Client constructor.
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

today = datetime.now().strftime("%B %d, %Y")

prompt = f"""
Today is {today}. You are a Canadian news editor. 
Provide a concise daily briefing of the top 3 most important news stories in Canada for today.

Include:
1. **National Headlines**: Major political or social events
2. **Economy & Business**: Key economic developments, market trends, or significant business news
3. **Health & Science**: Significant developments

Also include 2 noteworthy stories happening in the world that could impact Canada.

Format the output in clean Markdown with bold headers and brief summaries for each point. 
Do not use generic templates; provide specific facts from today's news.
"""

try:
    # 2. Use the new syntax: client.models.generate_content
    response = client.models.generate_content(
        model='gemini-2.0-flash', 
        contents=prompt
    )
    
    with open('daily_canada_news.md', 'w') as f:
        f.write(response.text)
        
    print(f"Daily news generated for {today}")
    
except Exception as e:
    print(f"Error: {e}")
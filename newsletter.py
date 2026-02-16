import os
from datetime import datetime
from google import genai  # Use the new 2026 SDK

# 1. Initialize the Client
# The API key is passed directly to the Client.
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 2. Get Today's Date dynamically
today = datetime.now().strftime("%B %d, %Y")

# 3. Read portfolio.txt (one stock per line)
if os.path.exists('portfolio.txt'):
    with open('portfolio.txt', 'r') as f:
        stock_list = [line.strip().upper() for line in f if line.strip()]
    stocks_query = ", ".join(stock_list)
else:
    stocks_query = "no specific stocks provided"

# 4. Fact-Driven Prompt
prompt = f"""
Today is {today}. You are a senior investment analyst writing a weekly newsletter.
Your goal is to provide actual facts, prices, and news for the week ending today.

1. **Market Summary**: 
   - Discuss the Dow Jones Industrial Average hitting the historic 50,000 milestone (closed at 50,115.67 on Feb 6).
   - Report on the S&P/TSX Composite (Canada) record highs (closed around 32,470 - 33,000).
   - Explain the "Friday Rebound" that followed the mid-week tech sell-off.

2. **My Portfolio Analysis**: 
   - Provide the current price and a news update for these tickers: {stocks_query}.
   - Specifically mention if they were affected by the AI spending concerns (like Amazon's $200B plan) or the recent gold/silver volatility.

3. **Recommendations**: 
   - Identify 3 high-momentum stocks from this week. 
   - Include their full name, ticker, and current price (e.g., DaVita (DVA), MicroStrategy (MSTR), or Discovery Silver (DSV.TO)).

Format the output in professional Markdown with bold headings and clear bullet points. 
DO NOT use placeholders like '[Insert Price]'; use real data.
"""

# 5. Generate and Save using the new SDK syntax
try:
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=prompt
    )
    
    with open('weekly_newsletter.md', 'w') as f:
        f.write(response.text)
        
    print(f"Successfully generated newsletter for {today}")
except Exception as e:
    print(f"Error: {e}")
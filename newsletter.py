import os
import google.generativeai as genai

# Initialize Gemini
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.5-flash')

# 1. Read portfolio.txt (one stock per line)
if os.path.exists('portfolio.txt'):
    with open('portfolio.txt', 'r') as f:
        # Strip whitespace and ignore empty lines
        stock_list = [line.strip() for line in f if line.strip()]
    stocks_query = ", ".join(stock_list)
else:
    stocks_query = "no specific stocks provided"

# 2. Refined Prompt
prompt = f"""
I am writing an investment newsletter for the week ending Feb 8, 2026.
Please provide:
1. **Market Summary**: A quick recap of US and Canadian markets.
2. **My Portfolio**: Check for any specific news, earnings, or major price moves for these tickers: {stocks_query}.
3. **Recommendations**: the top 3 stocks showing the most momentum this week (include the stock name and current price).

Format as a clean Markdown newsletter with bold headings and bullet points.
"""

# 3. Generate and Save
response = model.generate_content(prompt)
with open('weekly_newsletter.md', 'w') as f:
    f.write(response.text)
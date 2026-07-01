"""
Weekly Newsletter (Stock Market) Generator
"""

import os
import datetime
from .base import BaseGenerator


class NewsletterGenerator(BaseGenerator):
    """Generate weekly investment newsletter for stocks."""
    
    def __init__(self):
        super().__init__(topic="newsletter")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "weekly_newsletter.md")
        self.portfolio_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "portfolio.txt")
    
    def create_prompt(self, history: str) -> str:
        """Create the newsletter prompt."""
        today = datetime.datetime.now().strftime("%B %d, %Y")
        
        # Load stock portfolio
        stock_list = []
        if os.path.exists(self.portfolio_path):
            with open(self.portfolio_path, "r") as f:
                stock_list = [line.strip().upper() for line in f if line.strip()]
        
        stocks_query = ", ".join(stock_list) if stock_list else "no specific stocks provided"
        
        return f"""
Today is {today}. You are a senior investment analyst writing a weekly newsletter.
Your goal is to provide actual facts, prices, and news for the week ending today.

1. **Market Summary**: 
   - Discuss the health of the market for a beginner in finance

2. **My Portfolio Analysis**: 
   - Provide the current price and a news update for these tickers: {stocks_query}.
   - Specifically mention if they were affected by the AI spending concerns (like Amazon's $200B plan) or the recent gold/silver volatility.

3. **Recommendations**: 
   - Identify 3 high-momentum stocks from this week. 
   - Include their full name, ticker, and current price (e.g., DaVita (DVA), MicroStrategy (MSTR), or Discovery Silver (DSV.TO)).

Format the output in professional Markdown with bold headings and clear bullet points. 
DO NOT use placeholders like '[Insert Price]'; use real data.
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Newsletter doesn't use tracking IDs."""
        return f"Newsletter {datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the newsletter."""
        # No history tracking for newsletters
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(response_text)


def generate_newsletter():
    """Generate weekly newsletter."""
    generator = NewsletterGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_newsletter()

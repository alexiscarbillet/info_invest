"""
Pokemon TCG Investment Report Generator
"""

import os
import datetime
from .base import BaseGenerator


class PokemonGenerator(BaseGenerator):
    """Generate Pokemon TCG investment reports."""
    
    def __init__(self):
        super().__init__(topic="pokemon")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "pokemon_report.md")
        self.packs_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "pokemon_packs.txt")
    
    def create_prompt(self, history: str) -> str:
        """Create the Pokemon TCG prompt."""
        today = datetime.date.today().strftime("%B %d, %Y")
        
        # Load collection
        my_collection = ""
        if os.path.exists(self.packs_path):
            with open(self.packs_path, "r") as f:
                my_collection = f.read()
        
        discontinued_packs = """
- Sword & Shield Series (Ended production - May 2023)
- Battle Styles (Limited availability)
- Scarlet & Violet Base Set (Expected discontinuation: Q3 2026)
"""
        
        return f"""
You are a Pokémon trading card expert and investment analyst. 
Write a comprehensive monthly report analyzing Pokemon pack values and investment opportunities.

TODAY'S DATE: {today}

MY CURRENT COLLECTION:
{my_collection}

PACKS BEING DISCONTINUED/HARD TO FIND:
{discontinued_packs}

PREVIOUS REPORTS:
{history}

STRUCTURE:
1. CURRENT PACK VALUES: Analyze prices of the packs in my collection. 
2. INVESTMENT TRENDS: Identify which packs are gaining or losing value.
3. RECOMMENDATIONS: What should I buy/hold/sell this month?
4. MARKET OUTLOOK: What's happening in the Pokemon TCG market?

Format in professional Markdown with clear sections and data where possible.
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Generate tracking ID for Pokemon report."""
        return f"Pokemon-Report-{datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the Pokemon response."""
        tracking_id = self.extract_tracking_id(response_text)
        
        # Save to history (just date and brief)
        entry = f"- {tracking_id}"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# Pokemon TCG Investment Report\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(response_text)


def generate_pokemon():
    """Generate Pokemon TCG report."""
    generator = PokemonGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_pokemon()

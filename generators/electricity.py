"""
Electricity & Electronics Generator
"""

import os
import datetime
from .base import BaseGenerator


class ElectricityGenerator(BaseGenerator):
    """Generate electricity and electronics educational guides."""
    
    def __init__(self):
        super().__init__(topic="electricity")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "electricity_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the electricity prompt."""
        return f"""
You are an expert Electrical Engineer teaching a beginner. 
Write a weekly newsletter about a concept in electricity or basic electronics.

HISTORY OF PREVIOUS TOPICS:
{history}

STRUCTURE:
1. THE COMPONENT/CONCEPT: Pick a specific topic (e.g., MOSFETs, Capacitors, Inductors, Logic Gates, or Voltage Regulators).
2. CHARACTERISTICS: Describe the technical properties in detail (e.g., capacitance, switching speed, voltage ratings) and what they mean.
3. THE COMPARISON: Compare this to a similar or previous generation component (e.g., Why use a Transistor instead of a Vacuum Tube? Why an SSD's NAND flash over a HDD's magnetic platter?).
4. REAL-WORLD EXAMPLE: Give a specific example of where this is found in modern hardware (e.g., "This component is what allows your Smartphone battery to not explode while fast-charging").

Format in Markdown. Start with: "TOPIC: [Name]"
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract TOPIC from response as tracking ID."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TOPIC:" in line:
                return line.replace("TOPIC:", "").strip()
        return f"Electricity Concept {datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the electricity response."""
        topic = self.extract_tracking_id(response_text)
        
        # Remove TOPIC line from body
        lines = response_text.strip().split('\n')
        report_body = "\n".join([l for l in lines if "TOPIC:" not in l])
        
        # Save to history
        entry = f"- {topic} ({datetime.date.today()})"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# Electricity Guide: {topic}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(report_body)


def generate_electricity():
    """Generate electricity guide."""
    generator = ElectricityGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_electricity()

"""
Hardware Guide Generator
"""

import os
import datetime
from .base import BaseGenerator


class HardwareGenerator(BaseGenerator):
    """Generate hardware educational guides."""
    
    def __init__(self):
        super().__init__(topic="hardware")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "hardware_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the hardware prompt."""
        return f"""
You are a patient and expert Hardware Architect teaching a beginner. 
Write a weekly newsletter about a specific piece of computer hardware (GPU, CPU, RAM, SSD, or Motherboard).

HISTORY OF PREVIOUS TOPICS:
{history}

STRUCTURE:
1. THE TOPIC: Pick a specific modern component (e.g., NVIDIA RTX 50-series, AMD Ryzen 9000, or NVMe Gen5 SSDs).
2. THE "WHY": Explain why this is better than the previous generation in simple terms.
3. THE COMPARISON: Use a real-world analogy (e.g., comparing VRAM to a bigger toolbox).
4. USE CASES: Who should buy this? (A gamer? A video editor? An AI student?)
5. GLOSSARY: Explain 2-3 technical terms used in the article (e.g., what is a 'Teraflop' or 'Clock Speed'?).

Format in Markdown. Start with: "COMPONENT: [Name]"
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract COMPONENT from response as tracking ID."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "COMPONENT:" in line:
                return line.replace("COMPONENT:", "").strip()
        return f"Hardware Component {datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the hardware response."""
        component = self.extract_tracking_id(response_text)
        
        # Remove COMPONENT line from body
        lines = response_text.strip().split('\n')
        report_body = "\n".join([l for l in lines if "COMPONENT:" not in l])
        
        # Save to history
        entry = f"- {component} ({datetime.date.today()})"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# Hardware Guide: {component}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(report_body)


def generate_hardware():
    """Generate hardware guide."""
    generator = HardwareGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_hardware()

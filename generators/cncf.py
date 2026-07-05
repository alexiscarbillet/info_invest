"""
CNCF Projects Generator
"""

import os
import datetime
from .base import BaseGenerator


class CNCFGenerator(BaseGenerator):
    """Generate CNCF project deep dives."""
    
    def __init__(self):
        super().__init__(topic="cncf")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cncf_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the CNCF prompt."""
        today = datetime.date.today().strftime("%Y-%m-%d")
        return f"""
Today's Date: {today}
You are a Cloud Native expert. Write a detailed technical newsletter about ONE CNCF project (Graduated, Incubating, or Sandbox).

HISTORY & CONSTRAINTS:
{history}

RULES:
1. Do NOT reuse a project if it appears in the history from the last 6 months.
2. Focus on: What the project does, its architecture, and SPECIFIC updates from the LAST 6 MONTHS.
3. Format in Markdown.
4. IMPORTANT: The very first line MUST be: PROJECT_NAME: [Name]
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract PROJECT_NAME from response as tracking ID."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "PROJECT_NAME" in line.upper():
                return line.replace("PROJECT_NAME:", "").replace("PROJECT_NAME", "").replace("*", "").strip()
        return f"Cloud Native Project {datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the CNCF response."""
        project_name = self.extract_tracking_id(response_text)
        
        # Save to history
        entry = f"- {project_name} | {datetime.date.today()}"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# CNCF Project: {project_name}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(response_text)


def generate_cncf():
    """Generate CNCF project report."""
    generator = CNCFGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_cncf()

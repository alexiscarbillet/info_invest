"""
Cloud Services Deep Dive Generator
"""

import os
import datetime
from .base import BaseGenerator


class CloudGenerator(BaseGenerator):
    """Generate cloud services technical deep dives."""
    
    def __init__(self):
        super().__init__(topic="cloud")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cloud_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the cloud services prompt."""
        return f"""
You are a Senior Cloud Solutions Architect. 
Write a technical deep-dive newsletter (Markdown format) about ONE specific service from AWS, GCP, or Azure.

PREVIOUSLY COVERED TOPICS (DO NOT REPEAT THESE):
{history}

REQUIREMENTS:
- Pick a provider (AWS, Azure, or GCP) that wasn't the very last one used.
- Focus on a specific product (e.g., AWS Lambda, GCP Cloud Run, Azure CosmosDB).
- Include: Use Cases, Pros/Cons, and a "Pro-Tip" section.
- Be descriptive and professional.
- Start your response with the line: "NEW_TOPIC: [Provider] [Service Name]"
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract NEW_TOPIC from response as tracking ID."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "NEW_TOPIC" in line.upper():
                return line.replace("NEW_TOPIC:", "").replace("NEW_TOPIC", "").strip()
        return f"Cloud Service {datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the cloud response."""
        topic = self.extract_tracking_id(response_text)
        
        # Save to history
        entry = f"- {topic} (Date: {datetime.date.today()})"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# Cloud Services: {topic}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(response_text)


def generate_cloud():
    """Generate cloud services report."""
    generator = CloudGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_cloud()

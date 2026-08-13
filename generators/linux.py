"""
Linux Tips Generator
"""

import os
import datetime
from .base import BaseGenerator


class LinuxGenerator(BaseGenerator):
    """Generate practical Linux tips and systems administration guidance."""

    def __init__(self):
        super().__init__(topic="linux")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "linux_tips.md")

    def create_prompt(self, history: str) -> str:
        """Create the Linux tips prompt."""
        return f"""
You are a senior Linux systems engineer and teacher. Write a practical weekly Linux tips newsletter for developers and operators.

HISTORY OF PREVIOUS TIPS:
{history}

YOUR TASK:
- Focus on one Linux topic that helps with daily engineering or operations work (filesystem layout, process monitoring, permissions, systemd, networking, logs, package management, disk usage, SSH, kernel tuning, containers, or troubleshooting)
- Explain the concept clearly and show how it applies in real-world environments
- Include 2-4 concrete recommendations and at least one shell-friendly example
- Keep it actionable, technically precise, and beginner-friendly

OUTPUT FORMAT REQUIREMENTS:
- First line: "TIP_ID: [Short-Unique-Name]"
- Second line: "TOPIC: [Linux concept]"
- Then a Markdown report with sections: Overview, Why It Matters, Example Commands, Best Practices, Common Pitfalls
"""

    def extract_tracking_id(self, response_text: str) -> str:
        """Extract TIP_ID from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TIP_ID" in line.upper():
                return line.replace("TIP_ID:", "").replace("TIP_ID", "").replace("*", "").strip()
        return f"Linux-Tip-{datetime.date.today()}"

    def extract_topic(self, response_text: str) -> str:
        """Extract TOPIC from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TOPIC" in line.upper():
                return line.replace("TOPIC:", "").replace("TOPIC", "").replace("*", "").strip()
        return "Linux topic"

    def process_response(self, response_text: str):
        """Process and save the Linux response."""
        tip_id = self.extract_tracking_id(response_text)
        topic = self.extract_topic(response_text)

        entry = f"- {tip_id} | {topic} (Date: {datetime.date.today()})"
        self.save_entry(entry)

        with open(self.report_path, "w") as f:
            f.write(f"# Linux Tips: {tip_id}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(f"## Topic\n{topic}\n\n")
            f.write(response_text)


def generate_linux():
    """Generate Linux tips report."""
    generator = LinuxGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_linux()

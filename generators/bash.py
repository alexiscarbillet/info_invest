"""
Bash Tips Generator
"""

import os
import datetime
from .base import BaseGenerator


class BashGenerator(BaseGenerator):
    """Generate practical Bash tips and shell automation guidance."""

    def __init__(self):
        super().__init__(topic="bash")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "bash_tips.md")

    def create_prompt(self, history: str) -> str:
        """Create the Bash tips prompt."""
        return f"""
You are a senior systems engineer and shell scripting mentor. Write a practical weekly Bash tips newsletter for developers and operators.

HISTORY OF PREVIOUS TIPS:
{history}

YOUR TASK:
- Focus on one Bash topic that saves time or reduces production risk (arrays, pipelines, error handling, shell scripting patterns, cron jobs, sed/awk, quoting, find/xargs, jobs, exit codes, environment variables)
- Explain why it matters in real development and sysadmin workflows
- Give a concrete example and 2-4 recommended practices
- Keep the guidance technical and actionable

OUTPUT FORMAT REQUIREMENTS:
- First line: "TIP_ID: [Short-Unique-Name]"
- Second line: "TOPIC: [Bash concept]"
- Then a Markdown report with sections: Overview, Key Commands, Real-World Example, Best Practices, Common Pitfalls
"""

    def extract_tracking_id(self, response_text: str) -> str:
        """Extract TIP_ID from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TIP_ID" in line.upper():
                return line.replace("TIP_ID:", "").replace("TIP_ID", "").replace("*", "").strip()
        return f"Bash-Tip-{datetime.date.today()}"

    def extract_topic(self, response_text: str) -> str:
        """Extract TOPIC from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TOPIC" in line.upper():
                return line.replace("TOPIC:", "").replace("TOPIC", "").replace("*", "").strip()
        return "Bash topic"

    def process_response(self, response_text: str):
        """Process and save the Bash response."""
        tip_id = self.extract_tracking_id(response_text)
        topic = self.extract_topic(response_text)

        entry = f"- {tip_id} | {topic} (Date: {datetime.date.today()})"
        self.save_entry(entry)

        with open(self.report_path, "w") as f:
            f.write(f"# Bash Tips: {tip_id}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(f"## Topic\n{topic}\n\n")
            f.write(response_text)


def generate_bash():
    """Generate Bash tips report."""
    generator = BashGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_bash()

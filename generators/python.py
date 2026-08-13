"""
Python Tips Generator
"""

import os
import datetime
from .base import BaseGenerator


class PythonGenerator(BaseGenerator):
    """Generate practical Python tips and pattern guidance."""

    def __init__(self):
        super().__init__(topic="python")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "python_tips.md")

    def create_prompt(self, history: str) -> str:
        """Create the Python tips prompt."""
        return f"""
You are a staff Python engineer and educator. Write a practical weekly Python tips newsletter for engineers who want to write cleaner, faster, and more maintainable code.

HISTORY OF PREVIOUS TIPS:
{history}

YOUR TASK:
- Pick one Python topic with clear practical value (async/await, data classes, comprehensions, generators, context managers, typing, packaging, performance, testing, subprocesses, logging, or concurrency)
- Explain the concept in a way that is useful to serious developers and beginners alike
- Include 2-4 best practices, sample code, and caution areas
- Keep the newsletter deep but approachable

OUTPUT FORMAT REQUIREMENTS:
- First line: "TIP_ID: [Short-Unique-Name]"
- Second line: "TOPIC: [Python concept]"
- Then a Markdown report with sections: Overview, Why It Matters, Example, Best Practices, Common Pitfalls
"""

    def extract_tracking_id(self, response_text: str) -> str:
        """Extract TIP_ID from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TIP_ID" in line.upper():
                return line.replace("TIP_ID:", "").replace("TIP_ID", "").replace("*", "").strip()
        return f"Python-Tip-{datetime.date.today()}"

    def extract_topic(self, response_text: str) -> str:
        """Extract TOPIC from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TOPIC" in line.upper():
                return line.replace("TOPIC:", "").replace("TOPIC", "").replace("*", "").strip()
        return "Python topic"

    def process_response(self, response_text: str):
        """Process and save the Python response."""
        tip_id = self.extract_tracking_id(response_text)
        topic = self.extract_topic(response_text)

        entry = f"- {tip_id} | {topic} (Date: {datetime.date.today()})"
        self.save_entry(entry)

        with open(self.report_path, "w") as f:
            f.write(f"# Python Tips: {tip_id}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(f"## Topic\n{topic}\n\n")
            f.write(response_text)


def generate_python():
    """Generate Python tips report."""
    generator = PythonGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_python()

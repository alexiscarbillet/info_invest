"""
SQL Tips Generator
"""

import os
import datetime
from .base import BaseGenerator


class SQLGenerator(BaseGenerator):
    """Generate practical SQL tips and best-practice deep dives."""

    def __init__(self):
        super().__init__(topic="sql")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sql_tips.md")

    def create_prompt(self, history: str) -> str:
        """Create the SQL tips prompt."""
        return f"""
You are a senior SQL engineer and teacher. Write a practical weekly SQL tips newsletter for software engineers and analysts.

HISTORY OF PREVIOUS TIPS:
{history}

YOUR TASK:
- Pick one SQL topic that matters in real production work (JOINs, window functions, indexing, CTEs, deduplication, performance tuning, transactional design, query plans, etc.)
- Explain the concept clearly with examples and trade-offs
- Include 2-4 actionable tips and a sample query
- Keep the tone highly useful, technically accurate, and approachable

OUTPUT FORMAT REQUIREMENTS:
- On the first line, provide: "TIP_ID: [Short-Unique-Name]"
- On the second line, provide: "TOPIC: [SQL concept]"
- Then give a Markdown report with sections: Overview, Why It Matters, Example Query, Best Practices, Common Pitfalls
"""

    def extract_tracking_id(self, response_text: str) -> str:
        """Extract TIP_ID from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TIP_ID" in line.upper():
                return line.replace("TIP_ID:", "").replace("TIP_ID", "").replace("*", "").strip()
        return f"SQL-Tip-{datetime.date.today()}"

    def extract_topic(self, response_text: str) -> str:
        """Extract TOPIC from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TOPIC" in line.upper():
                return line.replace("TOPIC:", "").replace("TOPIC", "").replace("*", "").strip()
        return "SQL topic"

    def process_response(self, response_text: str):
        """Process and save the SQL response."""
        tip_id = self.extract_tracking_id(response_text)
        topic = self.extract_topic(response_text)

        entry = f"- {tip_id} | {topic} (Date: {datetime.date.today()})"
        self.save_entry(entry)

        with open(self.report_path, "w") as f:
            f.write(f"# SQL Tips: {tip_id}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(f"## Topic\n{topic}\n\n")
            f.write(response_text)


def generate_sql():
    """Generate SQL tips report."""
    generator = SQLGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_sql()

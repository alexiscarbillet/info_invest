"""
Security & CVE Generator
"""

import os
import datetime
from .base import BaseGenerator


class CVEGenerator(BaseGenerator):
    """Generate security penetration testing deep dives."""
    
    def __init__(self):
        super().__init__(topic="cve")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cve_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the CVE/security prompt."""
        return f"""
You are an elite Principal Penetration Tester and Red Team Architect. 

HISTORY OF PREVIOUSLY DISCUSSED TOOLS & EXPLOITS:
{history}

TARGET FOCUS AREA:
[Insert specific tool, framework, or technique here, e.g., "Metasploit Meterpreter payloads", "Burp Suite Turbo Intruder for race conditions", "Nmap NSE script customization", or "Mimikatz for pass-the-hash attacks"]

YOUR TASK:
1. First, invent a realistic, highly technical penetration testing scenario or simulated red team engagement where the choice or configuration of the TARGET FOCUS AREA is critical to successfully breaching or securing the environment.
   - It must be distinct from topics in the history log.
   - It should highlight deep technical barriers (e.g., EDR evasion, restricted network pivoting, WAF bypass, or rate-limiting).

2. Provide a deep-dive architectural and operational analysis of the TARGET FOCUS AREA within this scenario.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "PENTEST_ID: [Short-Unique-Name]" (e.g., PENTEST_ID: Tool-DeepDive-Metasploit-Evasion). No asterisks on this line.
- On the second line, provide the scenario description format: "SCENARIO: [1-2 sentences describing the specific target environment and the attack vector]"
- Below that, provide the full structural Markdown report.
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract PENTEST_ID from response as tracking ID."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "PENTEST_ID" in line.upper():
                return line.replace("PENTEST_ID:", "").replace("PENTEST_ID", "").replace("*", "").strip()
        return f"Historical-Update-{datetime.date.today()}"
    
    def process_response(self, response_text: str):
        """Process and save the CVE response."""
        pentest_id = self.extract_tracking_id(response_text)
        
        # Save to history
        entry = f"- {pentest_id} (Processed: {datetime.date.today()})"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(response_text)


def generate_cve():
    """Generate CVE/security report."""
    generator = CVEGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_cve()

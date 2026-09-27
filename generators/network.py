"""
Network Infrastructure Generator
"""

import os
import datetime
from .base import BaseGenerator


class NetworkGenerator(BaseGenerator):
    """Generate network infrastructure deep dives."""
    
    def __init__(self):
        super().__init__(topic="network")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "network_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the network prompt."""
        return f"""
You are an elite Senior Network Infrastructure & Cloud Architect who is also a patient, world-class educator. 

MY CURRENT KNOWLEDGE LEVEL:
I am a beginner with very limited knowledge of networking concepts. I want to learn how the internet and data networks actually work through practical, real-world examples.

PREVIOUSLY GENERATED TOPICS (DO NOT REPEAT ANY OF THESE):
{history if history else "None yet."}

TARGET FOCUS AREA:
Choose a fresh, unique networking concept that is NOT in the history list above (e.g., DNS Resolution, DHCP, SSL/TLS Handshakes, Content Delivery Networks (CDNs), Load Balancing, Network Address Translation (NAT), or HTTP/HTTPS). 

YOUR TASK:
1. First, invent a realistic, easy-to-understand business or engineering scenario where the TARGET FOCUS AREA is critical to making a website or app work (e.g., "A website failing to load because domain names aren't resolving," or "A checkout page throwing security certificate errors").
2. Provide a foundational, step-by-step architectural breakdown of the TARGET FOCUS AREA within this scenario.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "NET_ID: [Short-Unique-Name]" (e.g., NET_ID: Protocol-DeepDive-DNS). No asterisks on this line. Do not use a previous topic.
- On the second line, provide the scenario description format: "SCENARIO: [1-2 sentences describing the specific everyday digital problem]"
- Below that, provide the full structural Markdown report.
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract NET_ID from response as tracking ID."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "NET_ID" in line.upper():
                return line.replace("NET_ID:", "").replace("NET_ID", "").replace("*", "").strip()
        return f"Network-Concept-{datetime.date.today()}"
    
    def extract_scenario(self, response_text: str) -> str:
        """Extract SCENARIO from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "SCENARIO" in line.upper():
                return line.replace("SCENARIO:", "").replace("SCENARIO", "").replace("*", "").strip()
        return "Network scenario"
    
    def process_response(self, response_text: str):
        """Process and save the network response."""
        net_id = self.extract_tracking_id(response_text)
        scenario = self.extract_scenario(response_text)
        
        # Save to history
        entry = f"- {net_id} | {scenario[:60]}... (Date: {datetime.date.today()})"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# Network Deep Dive: {net_id}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(f"## Scenario\n> {scenario}\n\n")
            f.write(response_text)


def generate_network():
    """Generate network report."""
    generator = NetworkGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_network()

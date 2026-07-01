"""
AI & Deep Learning Architecture Generator
"""

import os
import datetime
from .base import BaseGenerator


class AIGenerator(BaseGenerator):
    """Generate AI & Deep Learning architecture deep dives."""
    
    def __init__(self):
        super().__init__(topic="ai")
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "ai_report.md")
    
    def create_prompt(self, history: str) -> str:
        """Create the AI architecture prompt."""
        return f"""
You are an elite Senior Deep Learning and Infrastructure Architect.

HISTORY OF PREVIOUSLY DISCUSSED ARCHITECTURES:
{history}

TARGET FOCUS AREA:
[Insert specific model, layer type, or vector database technology here, e.g., "Transformer Cross-Attention layers", "Mamba/State Space Models (SSMs)", "Pinecone's storage-compute separation", "Milvus segment-based architecture", or "RoPE (Rotary Position Embeddings)"]

YOUR TASK:
Provide a highly detailed, foundational, and architectural deep dive into the TARGET FOCUS AREA. Focus heavily on how the technology mathematically or structurally operates internally, and the specific technical engineering reasons why it is selected in practice.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line, provide a unique tracking ID format: "TECH_ID: [Short-Unique-Name]" (e.g., TECH_ID: Layer-DeepDive-CrossAttention). No asterisks on this line.
- On the second line, provide a brief definition format: "DEFINITION: [1-2 sentences defining exactly what this component/technology is]"
- Below that, provide the full structural Markdown report using the following sections:

  ## Technical Overview & Core Purpose
  Explain exactly why this specific technology or layer was engineered. What fundamental limitation of previous architectures (e.g., quadratic memory scaling, statelessness, index rebuilding costs) does it solve?

  ## Deep Dive: Internal Mechanics & Architecture
  A highly technical, step-by-step breakdown of how this component works internally. Explain the mathematical or data-structure flow. Use ASCII diagrams or code snippets where helpful to illustrate how data moves through this specific layer or database engine.

  ## Primary Strengths & Architectural Advantages
  A detailed, technical list explaining the precise reasons why an architect would choose to implement this technology (e.g., hardware utilization, $O(1)$ lookup speeds, sub-quadratic sequence scaling).

  ## Operational Bottlenecks & Failure Modes
  Explain the hidden costs, hardware constraints, or architectural conditions under which this technology degrades, fails to perform efficiently, or causes significant engineering friction.

  ## Ideal Production Deployments (When to Choose)
  Concrete engineering scenarios where this specific model, layer, or database architecture is the perfect tool for the job.
"""
    
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract TECH_ID from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "TECH_ID" in line.upper():
                return line.replace("TECH_ID:", "").replace("TECH_ID", "").replace("*", "").strip()
        return f"Dynamic-AI-{datetime.date.today()}"
    
    def extract_definition(self, response_text: str) -> str:
        """Extract DEFINITION from response."""
        lines = response_text.strip().split('\n')
        for line in lines:
            if "DEFINITION" in line.upper():
                return line.replace("DEFINITION:", "").replace("DEFINITION", "").replace("*", "").strip()
        return "AI/ML architecture component."
    
    def process_response(self, response_text: str):
        """Process and save the AI response."""
        tracking_id = self.extract_tracking_id(response_text)
        definition = self.extract_definition(response_text)
        
        # Save to history
        entry = f"- {tracking_id} | {definition[:80]}... (Date: {datetime.date.today()})"
        self.save_entry(entry)
        
        # Save full report
        with open(self.report_path, "w") as f:
            f.write(f"# AI Architecture Deep Dive: {tracking_id}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(response_text)


def generate_ai():
    """Generate AI architecture report."""
    generator = AIGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_ai()

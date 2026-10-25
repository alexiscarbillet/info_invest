"""
AI & Neural Network Fundamentals Generator.
Explains machine learning algorithms and neural network architectures simply and intuitively.
"""

import os
import datetime
import re
from .base import BaseGenerator


class AIGenerator(BaseGenerator):
    """Generate educational deep dives into AI algorithms and neural networks."""

    def __init__(self):
        super().__init__(topic="ai")
        self.report_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "ai_report.md"
        )

    def create_prompt(self, history: str) -> str:
        """Create the AI algorithm and neural network prompt."""
        return f"""
You are an inspiring, crystal-clear AI educator and engineer who excels at breaking down complex machine learning concepts into intuitive, approachable explanations.

Write an engaging newsletter edition explaining the fundamentals of ONE specific AI algorithm or neural network architecture simply and clearly.

HISTORY OF PREVIOUSLY DISCUSSED TOPICS (DO NOT REPEAT THESE):
{history}

TOPIC SELECTION:
Pick a foundational algorithm or neural network architecture (e.g., Convolutional Neural Networks (CNNs), Transformers & Self-Attention, Backpropagation & Gradient Descent, Recurrent Neural Networks (RNNs & LSTMs), Diffusion Models & Denoising, Mixture of Experts (MoE), Decision Trees & Random Forests, Generative Adversarial Networks (GANs), Vector Embeddings & Cosine Similarity, K-Means Clustering, Reinforcement Learning (Q-Learning / PPO), Autoencoders, etc.) that is not in the history log.

OUTPUT FORMAT REQUIREMENTS:
- On the very first line: "AI_TOPIC: [Name of Algorithm or Neural Network]" (e.g., AI_TOPIC: Convolutional Neural Networks (CNNs))
- On the second line: "ONE_LINER: [A friendly 1-sentence summary of what it does in plain English]"
- Below that, write the complete newsletter in Markdown using the following structure:

# 🧠 [Name of Algorithm / Architecture]: How It Works Explained Simply

## 💡 The Big Picture & Real-World Analogy
Start with a vivid, relatable analogy (e.g., how convolution is like flashlight filters looking for edges, or attention is like highlighting keywords with a marker) that makes the concept instantly click.

## ⚙️ How It Works Step-by-Step
Break down the mechanics in 3-4 simple, chronological steps.
Explain what happens to the data from input to output:
- What are the weights/parameters doing?
- How does the network learn or transform information?
Include a clear ASCII / text diagram illustrating the data flow or layers.

## 🔍 A Concrete Mini-Walkthrough
Walk through a small, tangible example (e.g. recognizing a 3x3 pixel smiley face, predicting the next word in a 3-word phrase, or adjusting weights after an error) so the reader can follow the numbers and intuition effortlessly.

## 🚀 Where It's Used in Modern AI
Highlight 2-3 real-world modern applications where this algorithm powers actual products (e.g., vision systems, large language models, recommendation engines).

## ⚠️ What It Struggles With (Limitations)
Explain in simple terms the main challenge or failure mode (e.g., computational cost, tendency to overfit, black-box interpretability).

TONE:
Warm, educational, visual, and accessible. Avoid dense academic gatekeeping and intimidating mathematical notation; prioritize mental models, intuition, and clarity.
"""

    def extract_tracking_id(self, response_text: str) -> str:
        """Extract AI_TOPIC from response."""
        lines = response_text.strip().split("\n")
        for line in lines:
            if "AI_TOPIC:" in line.upper():
                cleaned = re.sub(r"\*+", "", line)
                return cleaned.split(":", 1)[1].strip()
        return f"AI Algorithm {datetime.date.today()}"

    def extract_one_liner(self, response_text: str) -> str:
        """Extract ONE_LINER from response."""
        lines = response_text.strip().split("\n")
        for line in lines:
            if "ONE_LINER:" in line.upper():
                cleaned = re.sub(r"\*+", "", line)
                return cleaned.split(":", 1)[1].strip()
        return "Fundamental AI algorithm explained simply."

    def process_response(self, response_text: str):
        """Process and save the AI educational report."""
        topic = self.extract_tracking_id(response_text)
        one_liner = self.extract_one_liner(response_text)

        # Clean prompt metadata tags from body
        body_lines = []
        for line in response_text.strip().split("\n"):
            if any(tag in line.upper() for tag in ["AI_TOPIC:", "ONE_LINER:"]):
                continue
            body_lines.append(line)
        report_body = "\n".join(body_lines).strip()

        # Save to history
        entry = f"- {topic} | {one_liner[:90]} (Date: {datetime.date.today()})"
        self.save_entry(entry)

        # Save full report
        with open(self.report_path, "w", encoding="utf-8") as f:
            f.write(f"**Topic:** {topic}\n")
            f.write(f"**Generated:** {datetime.date.today()}\n\n")
            f.write(report_body)
            f.write("\n")


def generate_ai():
    """Generate AI algorithm and neural network educational guide."""
    generator = AIGenerator()
    generator.generate()


if __name__ == "__main__":
    generate_ai()

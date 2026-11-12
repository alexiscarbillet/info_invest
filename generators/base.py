"""
Base generator class with shared logic for all topics.
"""

import os
import json
from abc import ABC, abstractmethod
from datetime import datetime
from google import genai


class DataManager:
    """Manages consolidated JSON data file."""

    DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "history.json")

    @classmethod
    def ensure_data_file(cls):
        """Create data file if it doesn't exist."""
        os.makedirs(os.path.dirname(cls.DATA_FILE), exist_ok=True)
        if not os.path.exists(cls.DATA_FILE):
            with open(cls.DATA_FILE, "w") as f:
                json.dump({}, f, indent=2)

    @classmethod
    def load_history(cls, topic: str) -> str:
        """Load history for a specific topic."""
        cls.ensure_data_file()
        with open(cls.DATA_FILE, "r") as f:
            data = json.load(f)

        if topic not in data:
            data[topic] = {"entries": [], "created_at": datetime.now().isoformat()}
            with open(cls.DATA_FILE, "w") as f:
                json.dump(data, f, indent=2)

        # Return formatted history text
        entries = data[topic].get("entries", [])
        return "\n".join(entries) if entries else f"{topic} History Log:\n"

    @classmethod
    def append_entry(cls, topic: str, entry: str):
        """Append a new entry to topic history."""
        cls.ensure_data_file()
        with open(cls.DATA_FILE, "r") as f:
            data = json.load(f)

        if topic not in data:
            data[topic] = {"entries": [], "created_at": datetime.now().isoformat()}

        data[topic]["entries"].append(entry)
        data[topic]["updated_at"] = datetime.now().isoformat()

        with open(cls.DATA_FILE, "w") as f:
            json.dump(data, f, indent=2)


class BaseGenerator(ABC):
    """Base class for all generators."""

    def __init__(self, topic: str, model_name: str = "gemini-2.5-flash"):
        self.topic = topic
        self.model_name = os.getenv("GEMINI_MODEL", model_name)
        self.client = genai.Client(
            api_key=os.environ.get("GEMINI_API_KEY"),
            http_options={"api_version": "v1beta"}
        )
        self.data_manager = DataManager()

    def get_history(self) -> str:
        """Get formatted history for this topic."""
        return self.data_manager.load_history(self.topic)

    def save_entry(self, entry: str):
        """Save an entry to the topic history."""
        self.data_manager.append_entry(self.topic, entry)

    @abstractmethod
    def create_prompt(self, history: str) -> str:
        """Create the prompt for the AI. Override in subclasses."""
        pass

    @abstractmethod
    def extract_tracking_id(self, response_text: str) -> str:
        """Extract the tracking ID line from response. Override in subclasses."""
        pass

    @abstractmethod
    def process_response(self, response_text: str):
        """Process and save the response. Override in subclasses."""
        pass

    def generate(self, model: str = None):
        """Main generation workflow."""
        target_model = model or getattr(self, "model_name", "gemini-2.5-flash")
        history = self.get_history()
        prompt = self.create_prompt(history)

        print(f"🔄 Generating {self.topic} using {target_model}...")
        try:
            response = self.client.models.generate_content(
                model=target_model,
                contents=prompt
            )
        except Exception as e:
            if "404" in str(e) or "NOT_FOUND" in str(e) or "not found" in str(e).lower():
                fallback_model = "gemini-2.5-flash"
                if target_model != fallback_model:
                    print(f"⚠️ Warning: Model '{target_model}' failed ({e}). Retrying with fallback model '{fallback_model}'...")
                    response = self.client.models.generate_content(
                        model=fallback_model,
                        contents=prompt
                    )
                else:
                    raise
            else:
                raise

        self.process_response(response.text)
        print(f"✅ {self.topic} generated successfully!")

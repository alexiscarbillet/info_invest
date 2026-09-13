import os
import unittest
from unittest.mock import patch

from generators.canada_news import CanadaNewsGenerator


class CanadaNewsGeneratorTest(unittest.TestCase):
    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def test_prompt_includes_grenoble_france_and_eu_sections(self, _mock_client):
        generator = CanadaNewsGenerator()

        with patch.object(CanadaNewsGenerator, "fetch_stories", return_value=[]):
            prompt = generator.create_prompt("History Log:\n")

        self.assertIn("## Grenoble", prompt)
        self.assertIn("## France", prompt)
        self.assertIn("## EU and Europe", prompt)
        self.assertIn("Grenoble is a city located in the Auvergne-Rhône-Alpes region in south-eastern FRANCE", prompt)
        self.assertIn("France is a sovereign country in Europe", prompt)

    def test_grenoble_feeds_present(self):
        self.assertIn("Grenoble (Le Dauphiné Libéré)", CanadaNewsGenerator.FEEDS)
        self.assertIn("Grenoble (France 3 Alpes)", CanadaNewsGenerator.FEEDS)
        self.assertIn("Grenoble (Actu Grenoble)", CanadaNewsGenerator.FEEDS)
        self.assertIn("Grenoble (Place Gre'net)", CanadaNewsGenerator.FEEDS)


if __name__ == "__main__":
    unittest.main()


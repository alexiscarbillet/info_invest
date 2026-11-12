import os
import unittest
from unittest.mock import patch, MagicMock

from generators.ai import AIGenerator


class AIGeneratorTest(unittest.TestCase):
    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def setUp(self, _mock_client):
        self.generator = AIGenerator()
        self.generator.report_path = "test_ai_report.md"

    def tearDown(self):
        if os.path.exists("test_ai_report.md"):
            os.remove("test_ai_report.md")

    def test_create_prompt_requirements(self):
        prompt = self.generator.create_prompt("Previous: Transformers")
        self.assertIn("Previous: Transformers", prompt)
        self.assertIn("AI_TOPIC:", prompt)
        self.assertIn("ONE_LINER:", prompt)
        self.assertIn("The Big Picture & Real-World Analogy", prompt)
        self.assertIn("How It Works Step-by-Step", prompt)

    def test_extract_tracking_id_and_one_liner(self):
        sample_response = (
            "AI_TOPIC: Convolutional Neural Networks (CNNs)\n"
            "ONE_LINER: Neural networks that use sliding filters to detect spatial patterns like edges and shapes.\n"
            "# Content here\n"
        )
        topic = self.generator.extract_tracking_id(sample_response)
        one_liner = self.generator.extract_one_liner(sample_response)

        self.assertEqual(topic, "Convolutional Neural Networks (CNNs)")
        self.assertIn("sliding filters", one_liner)

    def test_process_response_saves_clean_report_and_history(self):
        sample_response = (
            "AI_TOPIC: Decision Trees\n"
            "ONE_LINER: Flowchart-like trees that make decisions by asking yes-no questions.\n"
            "# 🧠 Decision Trees: How It Works Explained Simply\n"
            "Content explaining trees simply.\n"
        )
        with patch.object(self.generator.data_manager, "append_entry") as mock_append:
            self.generator.process_response(sample_response)

            mock_append.assert_called_once()
            args = mock_append.call_args[0]
            self.assertEqual(args[0], "ai")
            self.assertIn("Decision Trees", args[1])

        self.assertTrue(os.path.exists("test_ai_report.md"))
        with open("test_ai_report.md", "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn("Decision Trees", content)
            self.assertNotIn("AI_TOPIC: Decision Trees", content)

    def test_generate_fallback_on_404_not_found(self):
        sample_response = MagicMock()
        sample_response.text = "AI_TOPIC: Test\nONE_LINER: Test\n# Content\n"
        
        # Simulate 404 error on first call (gemini-3-flash-preview) and success on second call
        error_404 = Exception("404 NOT_FOUND. {'error': {'code': 404, 'message': 'models/gemini-3-flash-preview is not found for API version v1'}}")
        self.generator.client.models.generate_content.side_effect = [error_404, sample_response]
        
        with patch.object(self.generator, "get_history", return_value=""), \
             patch.object(self.generator, "process_response"):
            self.generator.generate(model="gemini-3-flash-preview")
        
        # Verify generate_content was called twice: first with preview model, then with fallback
        self.assertEqual(self.generator.client.models.generate_content.call_count, 2)
        first_call = self.generator.client.models.generate_content.call_args_list[0]
        second_call = self.generator.client.models.generate_content.call_args_list[1]
        self.assertEqual(first_call.kwargs["model"], "gemini-3-flash-preview")
        self.assertEqual(second_call.kwargs["model"], "gemini-2.5-flash")


if __name__ == "__main__":
    unittest.main()

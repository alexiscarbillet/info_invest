import datetime as dt
import os
import unittest
from unittest.mock import patch

from generators.canada_law_news import CanadaLawNewsGenerator


class CanadaLawNewsGeneratorTest(unittest.TestCase):
    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def test_prompt_is_beginner_friendly_and_distinguishes_bills(self, _mock_client):
        generator = CanadaLawNewsGenerator()
        generator.now = dt.datetime(2026, 10, 1, tzinfo=dt.timezone.utc)
        generator.period_start = dt.date(2026, 9, 1)
        generator.period_end = dt.date(2026, 10, 1)

        with patch.object(generator, "fetch_sources", return_value="OFFICIAL SOURCES"):
            prompt = generator.create_prompt("History Log:\n")

        self.assertIn("reader with no legal training", prompt)
        self.assertIn("A bill is only a proposal until it receives Royal Assent", prompt)
        self.assertIn("## Federal Laws (Canada)", prompt)
        self.assertIn("## Quebec Laws and Regulations", prompt)
        self.assertIn("not legal advice", prompt)

    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def test_previous_full_month_period(self, _mock_client):
        generator = CanadaLawNewsGenerator()
        generator.now = dt.datetime(2026, 10, 1, tzinfo=dt.timezone.utc)
        current_month = generator.now.date().replace(day=1)
        generator.period_end = current_month
        generator.period_start = (current_month - dt.timedelta(days=1)).replace(day=1)

        self.assertTrue(generator._within_period("2026-09-30T23:00:00-04:00"))
        self.assertFalse(generator._within_period("2026-10-01T00:00:00Z"))
        self.assertFalse(generator._within_period("2026-08-31T23:59:59Z"))

    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def test_federal_acts_include_only_in_period_assent_and_clean_summary(self, _mock_client):
        generator = CanadaLawNewsGenerator()
        generator.period_start = dt.date(2026, 9, 1)
        generator.period_end = dt.date(2026, 10, 1)
        response = type(
            "Response",
            (),
            {
                "json": lambda self: [
                    {
                        "ReceivedRoyalAssent": True,
                        "ReceivedRoyalAssentDateTime": "2026-09-10T12:00:00-04:00",
                        "NumberCode": "C-10",
                        "ParliamentNumber": 45,
                        "SessionNumber": 1,
                        "ShortTitle": "A New Act",
                        "LongTitle": "An Act with a new title",
                        "ShortLegislativeSummaryEn": "<p>It changes a right.</p>",
                    },
                    {
                        "ReceivedRoyalAssent": False,
                        "ReceivedRoyalAssentDateTime": "2026-09-11T12:00:00-04:00",
                        "NumberCode": "C-11",
                        "ParliamentNumber": 45,
                        "SessionNumber": 1,
                        "ShortTitle": "Still a Bill",
                    },
                ]
            },
        )()

        with patch.object(generator, "_request", return_value=response):
            acts = generator._fetch_federal_acts()

        self.assertEqual(len(acts), 1)
        self.assertEqual(acts[0]["title"], "A New Act")
        self.assertEqual(acts[0]["summary"], "It changes a right.")
        self.assertIn("c-10", acts[0]["link"])

    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def test_federal_feed_ignores_republished_consolidated_index(self, _mock_client):
        generator = CanadaLawNewsGenerator()
        generator.period_start = dt.date(2026, 9, 1)
        generator.period_end = dt.date(2026, 10, 1)
        response = type(
            "Response",
            (),
            {
                "content": b"""
                    <rss><channel><item>
                    <title>Canada Gazette - Consolidated Index of Statutory Instruments</title>
                    <link>https://example.gov/index.html</link>
                    <pubDate>Tue, 29 Sep 2026 09:00:00 -0500</pubDate>
                    </item></channel></rss>
                """
            },
        )()

        with patch.object(generator, "_request", return_value=response) as request:
            instruments = generator._fetch_federal_regulations()

        self.assertEqual(instruments, [])
        request.assert_called_once_with(generator.FEDERAL_GAZETTE_URL)

    @patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}, clear=False)
    @patch("generators.base.genai.Client")
    def test_federal_gazette_extracts_relative_instrument_links(self, _mock_client):
        generator = CanadaLawNewsGenerator()
        generator.period_start = dt.date(2026, 9, 1)
        generator.period_end = dt.date(2026, 10, 1)
        feed = type(
            "Response",
            (),
            {
                "content": b"""
                    <rss><channel><item>
                    <title>Canada Gazette - Part II, September 23, 2026</title>
                    <link>https://gazette.gc.ca/rp-pr/p2/2026/2026-09-23/html/index-eng.html</link>
                    <pubDate>Wed, 23 Sep 2026 09:00:00 -0500</pubDate>
                    </item></channel></rss>
                """
            },
        )()
        issue = type(
            "Response",
            (),
            {
                "text": '<a href="sor-dors184-eng.html">Example Regulation</a>'
            },
        )()
        instrument = type("Response", (), {"text": "New requirements apply."})()

        with patch.object(
            generator, "_request", side_effect=[feed, issue, instrument]
        ):
            instruments = generator._fetch_federal_regulations()

        self.assertEqual(len(instruments), 1)
        self.assertEqual(instruments[0]["title"], "Example Regulation")
        self.assertIn("New requirements apply", instruments[0]["text"])


if __name__ == "__main__":
    unittest.main()
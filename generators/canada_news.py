"""Daily Canada news email generated from RSS feeds."""

import datetime as dt
import email.utils
import os
import re
import xml.etree.ElementTree as ET

import requests

from .base import BaseGenerator


class CanadaNewsGenerator(BaseGenerator):
    """Collect the last 24 hours of Canada-focused RSS stories."""

    FEEDS = {
        "Montreal": "https://www.cbc.ca/cmlink/rss-montreal",
        "Canada": "https://www.cbc.ca/cmlink/rss-canada",
        "Technology": "https://www.cbc.ca/cmlink/rss-technology",
        "Montreal (Global News)": "https://globalnews.ca/montreal/feed/",
        "Canada (Global News)": "https://globalnews.ca/canada/feed/",
        "Grenoble (France Bleu)": "https://www.francebleu.fr/rss/grenoble",
        "France (Le Monde)": "https://www.lemonde.fr/rss/une.xml",
        "Europe (Euractiv)": "https://www.euractiv.com/feed/",
        "Europe (Reuters)": "https://feeds.reuters.com/reuters/worldNews",
    }

    TOPICS = {
        "Montreal": re.compile(r"montreal|quebec|laval|longueuil|south shore", re.I),
        "Grenoble": re.compile(
            r"grenoble|isère|alpes|saint martin d'hères|echirolles|voiron|vienne|ghislieri|la tronche|gieres",
            re.I,
        ),
        "France": re.compile(
            r"france|paris|lyon|marseille|bordeaux|toulouse|nantes|rennes|french|macron|government|president|tax|budget|election|immigration|justice",
            re.I,
        ),
        "EU and Europe": re.compile(
            r"europe|european union|eu|eurozone|brussels|brexit|schengen|commission|parliament|euro|migration|defense|trade|sanctions",
            re.I,
        ),
        "Canada-US relations": re.compile(
            r"united states|u\.s\.|\bus\b|american|washington|trump|tariff|border|trade", re.I
        ),
        "Technology and innovation": re.compile(
            r"technology|tech|artificial intelligence|\bai\b|cyber|startup|innovation|quantum|semiconductor|software", re.I
        ),
    }
    MAX_STORIES_PER_TOPIC = 8

    def __init__(self):
        super().__init__(topic="canada_news")
        self.report_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "canada_news.md"
        )
        self.now = dt.datetime.now(dt.timezone.utc)

    def fetch_stories(self):
        """Fetch and normalize stories published during the last 24 hours."""
        cutoff = self.now - dt.timedelta(hours=24)
        stories = []

        for source, url in self.FEEDS.items():
            try:
                response = requests.get(
                    url,
                    headers={"User-Agent": "info-invest-canada-news/1.0"},
                    timeout=15,
                )
                response.raise_for_status()
                root = ET.fromstring(response.content)
            except (requests.RequestException, ET.ParseError) as error:
                print(f"⚠️  Could not read {source}: {error}")
                continue

            for item in root.findall(".//item"):
                published = self._published_at(item)
                title = self._text(item.find("title"))
                link = self._text(item.find("link"))
                description = self._text(item.find("description"))
                if title and link and published and published >= cutoff:
                    stories.append(
                        {
                            "title": title,
                            "link": link,
                            "description": re.sub(r"<[^>]+>", "", description).strip(),
                            "source": source,
                            "published": published,
                        }
                    )

        unique = {story["link"]: story for story in stories}
        return sorted(unique.values(), key=lambda story: story["published"], reverse=True)

    @staticmethod
    def _text(element):
        return element.text.strip() if element is not None and element.text else ""

    @staticmethod
    def _published_at(item):
        raw_date = CanadaNewsGenerator._text(item.find("pubDate"))
        if not raw_date:
            raw_date = CanadaNewsGenerator._text(item.find("published"))
        if not raw_date:
            return None
        try:
            published = email.utils.parsedate_to_datetime(raw_date)
            return published.astimezone(dt.timezone.utc)
        except (TypeError, ValueError, OverflowError):
            return None

    def create_prompt(self, history: str) -> str:
        stories = self.fetch_stories()
        self.stories = stories
        topic_blocks = []
        for topic, pattern in self.TOPICS.items():
            matching_stories = [
                story
                for story in stories
                if pattern.search(f"{story['title']} {story['description']}")
            ][: self.MAX_STORIES_PER_TOPIC]
            story_text = "\n".join(
                f"- [{story['source']}] {story['title']} | {story['link']}\n  {story['description']}"
                for story in matching_stories
            ) or "No matching stories in the last 24 hours."
            topic_blocks.append(f"### {topic}\n{story_text}")
        grouped_topics = "\n\n".join(topic_blocks)

        return f"""
You are writing a concise daily email briefing about news in Canada.

The briefing must use only the RSS stories below. Do not invent facts. Clearly say when a topic has no relevant stories.

RSS STORIES FROM THE LAST 24 HOURS (UTC), GROUPED BY TOPIC:
{grouped_topics}

PREVIOUS BRIEFING HISTORY:
{history}

Write Markdown with this exact structure:
# Canada Daily Briefing - {self.now.date().isoformat()}
## Montreal
## Grenoble
## France
## EU and Europe
## Canada-US Relations
## Technology and Innovation in Canada
## What to Watch

For each section, select the most relevant stories, summarize each in 2-3 sentences, explain why it matters, and include the source link. Keep the email readable in under five minutes. Mention the publication date when useful. Do not repeat the same story in multiple sections unless it genuinely belongs in both.
"""

    def extract_tracking_id(self, response_text: str) -> str:
        return f"Canada-Daily-{self.now.date().isoformat()}"

    def process_response(self, response_text: str):
        self.save_entry(
            f"- {self.extract_tracking_id(response_text)} | Daily Canada news briefing (Date: {self.now.date().isoformat()})"
        )
        with open(self.report_path, "w", encoding="utf-8") as report:
            report.write(response_text)


def generate_canada_news():
    """Generate the daily Canada news email."""
    CanadaNewsGenerator().generate()


if __name__ == "__main__":
    generate_canada_news()
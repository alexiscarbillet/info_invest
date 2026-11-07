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
        "Montreal (CBC)": "https://www.cbc.ca/cmlink/rss-canada-montreal",
        "Montreal (Global News)": "https://globalnews.ca/montreal/feed/",
        "Canada (CBC)": "https://www.cbc.ca/cmlink/rss-canada",
        "Canada (Global News)": "https://globalnews.ca/canada/feed/",
        "Technology (CBC)": "https://www.cbc.ca/cmlink/rss-technology",
        "Grenoble (Le Dauphiné Libéré)": "https://www.ledauphine.com/isere/rss",
        "Grenoble (France 3 Alpes)": "https://france3-regions.francetvinfo.fr/auvergne-rhone-alpes/isere/grenoble/rss",
        "Grenoble (Actu Grenoble)": "https://actu.fr/grenoble/rss.xml",
        "Grenoble (Place Gre'net)": "https://www.placegrenet.fr/feed",
        "France (Le Monde)": "https://www.lemonde.fr/rss/une.xml",
        "France (Franceinfo)": "https://www.francetvinfo.fr/titres.rss",
        "Europe (France 24)": "https://www.france24.com/fr/europe/rss",
        "Europe (BBC)": "https://feeds.bbci.co.uk/news/world/europe/rss.xml",
    }

    TOPICS = {
        "Montreal": re.compile(
            r"montreal|montréal|quebec|québec|laval|longueuil|south shore|rive-sud|legault|plante",
            re.I,
        ),
        "Grenoble": re.compile(
            r"grenoble|isère|isere|alpes|dauphiné|dauphine|échirolles|echirolles|saint-martin-d'hères|saint martin d'hères|meylan|fontaine|voiron|vienne|la tronche|gières|gieres|chartreuse|vercors|belledonne|piolle|ruffin",
            re.I,
        ),
        "France": re.compile(
            r"france|paris|lyon|marseille|bordeaux|toulouse|nantes|rennes|french|français|française|macron|barnier|matignon|élysée|elysee|assemblée nationale|senat|sénat|gouvernement français",
            re.I,
        ),
        "EU and Europe": re.compile(
            r"europe|european union|union européenne|\beu\b|\bue\b|eurozone|brussels|bruxelles|brexit|schengen|commission européenne|european commission|parlement européen|ukraine|zelensky|nato|otan",
            re.I,
        ),
        "Canada-US relations": re.compile(
            r"united states|u\.s\.|\bus\b|american|états-unis|washington|trump|tariff|tarif|douane|border|frontière|trade dispute|cma|usmca|aceum",
            re.I,
        ),
        "Technology and innovation": re.compile(
            r"technology|technologie|tech|artificial intelligence|intelligence artificielle|\bai\b|\bia\b|cyber|startup|start-up|innovation|quantum|quantique|semiconductor|semiconducteur|software|logiciel",
            re.I,
        ),
    }
    MAX_STORIES_PER_TOPIC = 8

    def __init__(self):
        super().__init__(topic="canada_news")
        # Ensure model initialization uses a valid model (e.g. gemini-2.5-flash or gemini-1.5-flash)
        if hasattr(self, "model_name") and "gemini-3-flash-preview" in getattr(self, "model_name", ""):
            self.model_name = "gemini-2.5-flash"

        self.report_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "canada_news.md"
        )
        self.now = dt.datetime.now(dt.timezone.utc)

    def fetch_stories(self):
        """Fetch and normalize stories published during the last 24 hours."""
        cutoff = self.now - dt.timedelta(hours=24)
        stories = []

        # Standard headers to bypass basic anti-bot / 403 blocks
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
        }

        for source, url in self.FEEDS.items():
            try:
                response = requests.get(
                    url,
                    headers=headers,
                    timeout=15,
                )
                response.raise_for_status()
                root = ET.fromstring(response.content)
            except Exception as error:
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
            matching_stories = []
            for story in stories:
                is_match = False
                if topic == "Grenoble" and story["source"].startswith("Grenoble"):
                    is_match = True
                elif topic == "France" and story["source"].startswith("France"):
                    is_match = True
                elif topic == "EU and Europe" and story["source"].startswith("Europe"):
                    is_match = True
                elif topic == "Montreal" and story["source"].startswith("Montreal"):
                    is_match = True
                elif pattern.search(f"{story['title']} {story['description']}"):
                    is_match = True

                if is_match:
                    matching_stories.append(story)

            matching_stories = matching_stories[: self.MAX_STORIES_PER_TOPIC]
            story_text = "\n".join(
                f"- [{story['source']}] {story['title']} | {story['link']}\n  {story['description']}"
                for story in matching_stories
            ) or "No matching stories in the last 24 hours."
            topic_blocks.append(f"### {topic}\n{story_text}")
        grouped_topics = "\n\n".join(topic_blocks)

        return f"""
You are writing a concise daily executive news email briefing.

CRITICAL GEOGRAPHICAL INSTRUCTIONS:
- Grenoble is a city located in the Auvergne-Rhône-Alpes region in south-eastern FRANCE (Isère department), NOT in Canada.
- France is a sovereign country in Europe, NOT part of Canada.
- Montreal is a city in Quebec, Canada.
- Never state, imply, or confuse Grenoble or France as being in Canada. Keep the geographic contexts distinct and accurate.

The briefing must use only the RSS stories below. Do not invent facts. Clearly say when a topic has no relevant stories.

RSS STORIES FROM THE LAST 24 HOURS (UTC), GROUPED BY TOPIC:
{grouped_topics}

PREVIOUS BRIEFING HISTORY:
{history}

Write Markdown with this exact structure:
# Daily News Briefing - {self.now.date().isoformat()}
## Montreal
## Grenoble
## France
## EU and Europe
## Canada-US Relations
## Technology and Innovation
## What to Watch

For each section:
- Select the most relevant stories.
- Summarize each in 2-3 concise sentences explaining the news and why it matters.
- Include the source link for every story.
- Maintain accurate geography (e.g., Grenoble is in France / Isère; Montreal is in Canada).
- Keep the email readable in under five minutes.
- Mention publication details when helpful.
- Do not duplicate the exact same story across multiple sections unless it genuinely belongs to both.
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

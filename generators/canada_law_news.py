"""Monthly plain-language newsletter about new Canadian and Quebec laws."""

import datetime as dt
import email.utils
import html
import io
import json
import os
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin

import requests

from .base import BaseGenerator


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.links = []
        self._link = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._link = {"href": dict(attrs).get("href", ""), "text": []}

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.parts.append(text)
            if self._link is not None:
                self._link["text"].append(text)

    def handle_endtag(self, tag):
        if tag == "a" and self._link is not None:
            self._link["text"] = " ".join(self._link["text"])
            self.links.append(self._link)
            self._link = None


class _GazetteRows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self._row = None
        self._anchor = None

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "tr":
            self._row = {"text": [], "links": []}
        elif self._row is not None and tag == "a":
            self._anchor = {"href": attributes.get("href", ""), "text": []}

    def handle_data(self, data):
        if self._row is not None:
            value = data.strip()
            if value:
                self._row["text"].append(value)
                if self._anchor is not None:
                    self._anchor["text"].append(value)

    def handle_endtag(self, tag):
        if tag == "a" and self._anchor is not None and self._row is not None:
            self._anchor["text"] = " ".join(self._anchor["text"])
            self._row["links"].append(self._anchor)
            self._anchor = None
        elif tag == "tr" and self._row is not None:
            self._row["text"] = " ".join(self._row["text"])
            self.rows.append(self._row)
            self._row = None


class CanadaLawNewsGenerator(BaseGenerator):
    """Generate a monthly explainer from official legislation publications."""

    FEDERAL_BILLS_URL = "https://www.parl.ca/legisinfo/en/bills/json"
    FEDERAL_GAZETTE_URL = "https://gazette.gc.ca/rss/p2-eng.xml"
    QUEBEC_GAZETTE_URL = (
        "https://www.publicationsduquebec.gouv.qc.ca/"
        "gazette-officielle/part-2-laws-and-regulations/"
    )
    MAX_INSTRUMENTS = 8
    MAX_INSTRUMENT_TEXT = 2500

    def __init__(self):
        super().__init__(topic="canada_law_news")
        self.report_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "canada_law_news.md"
        )
        self.now = dt.datetime.now(dt.timezone.utc)
        current_month = self.now.date().replace(day=1)
        self.period_end = current_month
        self.period_start = (current_month - dt.timedelta(days=1)).replace(day=1)

    def _request(self, url):
        response = requests.get(
            url,
            headers={"User-Agent": "info_invest legal newsletter (contact: repo owner)"},
            timeout=10,
        )
        response.raise_for_status()
        return response

    def _within_period(self, value):
        try:
            date = dt.datetime.fromisoformat(value.replace("Z", "+00:00")).date()
        except (AttributeError, TypeError, ValueError):
            return False
        return self.period_start <= date < self.period_end

    def _fetch_federal_acts(self):
        data = self._request(self.FEDERAL_BILLS_URL).json()
        acts = []
        for bill in data:
            assent_date = bill.get("ReceivedRoyalAssentDateTime")
            if not bill.get("ReceivedRoyalAssent") or not self._within_period(assent_date):
                continue
            parliament = bill.get("ParliamentNumber")
            session = bill.get("SessionNumber")
            bill_number = bill.get("NumberCode", "").lower()
            acts.append(
                {
                    "title": bill.get("ShortTitle") or bill.get("LongTitle"),
                    "bill": bill.get("NumberCode"),
                    "assent_date": assent_date[:10],
                    "status": "Received Royal Assent",
                    "statute": f"{bill.get('StatuteYear') or ''}, chapter {bill.get('StatuteChapter') or ''}".strip(
                        ", "
                    ),
                    "summary": self._clean_html(
                        bill.get("ShortLegislativeSummaryEn", "")
                    ),
                    "link": f"https://www.parl.ca/legisinfo/en/bill/{parliament}-{session}/{bill_number}",
                }
            )
        return acts

    @staticmethod
    def _clean_html(source):
        parser = _TextExtractor()
        parser.feed(source or "")
        return " ".join(parser.parts)

    def _fetch_federal_instrument(self, url):
        page = self._request(url)
        return self._clean_html(page.text)[: self.MAX_INSTRUMENT_TEXT]

    def _fetch_federal_regulations(self):
        response = self._request(self.FEDERAL_GAZETTE_URL)
        root = ET.fromstring(response.content)
        instruments = []
        for item in root.findall(".//item"):
            issue_title = item.findtext("title", "").strip()
            if "consolidated index" in issue_title.lower():
                continue
            raw_date = item.findtext("pubDate", "")
            try:
                published = email.utils.parsedate_to_datetime(raw_date).date()
            except (TypeError, ValueError, OverflowError):
                continue
            if self.period_start <= published < self.period_end:
                issue_url = item.findtext("link", "").strip()
                try:
                    issue_page = self._request(issue_url)
                except requests.RequestException:
                    continue
                parser = _TextExtractor()
                parser.feed(issue_page.text)
                for link in parser.links:
                    if not re.search(r"(?:sor-dors|si-tr)[^/]+-eng\.html$", link["href"]):
                        continue
                    if len(instruments) >= self.MAX_INSTRUMENTS:
                        return instruments
                    instrument_url = urljoin(issue_url, link["href"])
                    try:
                        text = self._fetch_federal_instrument(instrument_url)
                    except requests.RequestException:
                        text = "Official text could not be fetched automatically."
                    instruments.append(
                        {
                            "title": link["text"],
                            "published": published.isoformat(),
                            "link": instrument_url,
                            "text": text,
                        }
                    )
        return instruments

    def _fetch_quebec_instrument_text(self, url):
        from pypdf import PdfReader

        response = self._request(url)
        reader = PdfReader(io.BytesIO(response.content))
        text = " ".join(page.extract_text() or "" for page in reader.pages[:3])
        return re.sub(r"\s+", " ", text)[: self.MAX_INSTRUMENT_TEXT]

    def _fetch_quebec_gazettes(self):
        from pypdf.errors import PdfReadError

        response = self._request(self.QUEBEC_GAZETTE_URL)
        parser = _GazetteRows()
        parser.feed(response.text)
        issues = []
        for row in parser.rows:
            date_match = re.search(r"\b(\d{2})-(\d{2})-(\d{4})\b", row["text"])
            if not date_match:
                continue
            day, month, year = map(int, date_match.groups())
            published = dt.date(year, month, day)
            if not self.period_start <= published < self.period_end:
                continue
            detail_link = next(
                (
                    link
                    for link in row["links"]
                    if "gazetteId" in link["href"]
                ),
                None,
            )
            if detail_link is None:
                continue
            detail_url = urljoin(
                self.QUEBEC_GAZETTE_URL, html.unescape(detail_link["href"])
            )
            try:
                detail = self._request(detail_url)
            except requests.RequestException:
                continue
            contents = _TextExtractor()
            contents.feed(detail.text)
            for link in contents.links:
                if not link["href"].lower().endswith(".pdf"):
                    continue
                if len(issues) >= self.MAX_INSTRUMENTS:
                    return issues
                document_url = urljoin(detail_url, html.unescape(link["href"]))
                try:
                    text = self._fetch_quebec_instrument_text(document_url)
                except (requests.RequestException, PdfReadError, ValueError):
                    text = "PDF text could not be extracted automatically."
                issues.append(
                    {
                        "title": html.unescape(link["text"]),
                        "published": published.isoformat(),
                        "link": document_url,
                        "text": text,
                    }
                )
        return issues

    def fetch_sources(self):
        """Collect official publication metadata for the previous full month."""
        source_fetchers = (
            ("FEDERAL ACTS", self._fetch_federal_acts),
            ("FEDERAL GAZETTE PART II (REGULATIONS AND OTHER INSTRUMENTS)", self._fetch_federal_regulations),
            ("QUEBEC LAWS AND REGULATIONS", self._fetch_quebec_gazettes),
        )
        sections = []
        for label, fetcher in source_fetchers:
            try:
                items = fetcher()
                sections.append(f"{label}:\n{json.dumps(items, ensure_ascii=True, indent=2)}")
            except (requests.RequestException, ValueError, ET.ParseError) as error:
                sections.append(f"{label}: SOURCE UNAVAILABLE ({error})")
        return "\n\n".join(sections)

    def create_prompt(self, history: str) -> str:
        sources = self.fetch_sources()
        period = self.period_start.strftime("%B %Y")
        return f"""
You write a monthly, beginner-friendly legal-rights newsletter for a reader with no legal training.
Explain unfamiliar legal terms in everyday language. Be calm, practical, and precise.

REPORTING PERIOD: {period}
OFFICIAL SOURCE RECORDS:
{sources}

PREVIOUS NEWSLETTERS:
{history}

Rules:
- Use only the official source records above. Do not invent provisions, rights, penalties, affected groups, or dates.
- Include federal Acts only when the source says they received Royal Assent during this reporting period.
- A bill is only a proposal until it receives Royal Assent. Do not describe a bill as law.
- Gazette Part II publications are regulations or other delegated rules, not necessarily Acts of Parliament. Label them accurately.
- Distinguish when something received Royal Assent, when it was published, and when it comes into force. If a commencement date is not in the sources, say it is not confirmed here.
- Explain who may be affected, what practical right, duty, or choice may change, and one sensible next step if supported by the source.
- Do not provide individualized legal advice. Remind readers that laws can have exceptions and that the linked official text controls.
- Link every reported item to its official source. If a source is unavailable or has no qualifying items, say so; do not fill the gap with guesses.
- Write in English. Keep this approachable and scannable, with short paragraphs and explanations of legal vocabulary.

Write Markdown with this structure:
# Canada & Quebec: New Laws, Plainly Explained - {period}
## The Short Version
## Federal Laws (Canada)
## Federal Regulations
## Quebec Laws and Regulations
## What This Means for Your Rights
## Important Note

In the final note, say this is general legal information, not legal advice, and point readers to the official texts linked above.
"""

    def extract_tracking_id(self, response_text: str) -> str:
        return f"Canada-Law-News-{self.period_start:%Y-%m}"

    def process_response(self, response_text: str):
        self.save_entry(
            f"- {self.extract_tracking_id(response_text)} | Monthly Canada and Quebec law newsletter"
        )
        with open(self.report_path, "w", encoding="utf-8") as report:
            report.write(response_text)


def generate_canada_law_news():
    """Generate the monthly Canada and Quebec law newsletter."""
    CanadaLawNewsGenerator().generate()


if __name__ == "__main__":
    generate_canada_law_news()
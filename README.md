# info_invest

A Python-based content generation and monitoring toolkit for producing AI-assisted research briefings, market/technology summaries, and alert reports from live feeds and trusted sources.

The project combines RSS and API-driven data collection with Gemini-based synthesis to generate Markdown deliverables such as Canada-focused news digests, legal/regulatory updates, and CVE monitoring reports.

## Highlights

- Unified CLI for running many generators from one entry point
- Live RSS/data collection for current affairs and security monitoring
- AI-generated Markdown output for human-readable reporting
- Persistent topic history in `data/history.json`
- Output files checked into the repo for review and reuse

## Supported generators

The CLI exposes these generator names:

- `ai`
- `architecture`
- `cloud`
- `cncf`
- `electricity`
- `hardware`
- `network`
- `sql`
- `bash`
- `python`
- `linux`
- `canada_news`
- `canada_law_news`
- `cve_alerts`
- `nasdaq_watch`: the Nasdaq-100's top 50 of the year and bottom 20 of the day (`stocks_to_watch.md`, every weekday after the US close; no API key)
- `all`

## Repository layout

```text
info_invest/
├── cli.py                     # main command-line entry point
├── generators/                # topic-specific generator modules
│   ├── __init__.py
│   ├── ai.py
│   ├── architecture.py
│   ├── bash.py
│   ├── base.py                # shared Gemini + history logic
│   ├── canada_law_news.py
│   ├── canada_news.py
│   ├── cloud.py
│   ├── cncf.py
│   ├── cve_alerts.py
│   ├── electricity.py
│   ├── hardware.py
│   ├── linux.py
│   ├── nasdaq.py              # Nasdaq-100 stocks to watch (Wikipedia + Yahoo Finance)
│   ├── network.py
│   ├── python.py
│   └── sql.py
├── data/
│   └── history.json           # persisted topic history
├── tests/                     # unittest coverage for key generators
├── canada_news.md             # generated Canada briefing example
├── cve_alerts.md              # generated CVE alert example
├── stocks_to_watch.md         # generated Nasdaq-100 list, updated every weekday
├── pyproject.toml / uv.lock   # dependencies; uv.lock pins exact versions with hashes
├── migrate_to_json.py         # data migration helper
└── README.md
```

## Prerequisites

- [uv](https://docs.astral.sh/uv/) (it installs Python 3.13 from `.python-version`)
- A Gemini API key from Google AI Studio / Vertex-style access
- Internet access for RSS feeds and public source retrieval

## Installation

1. Clone the repository:

```bash
git clone <repo-url>
cd info_invest
```

2. Install the locked dependencies (creates `.venv`):

```bash
uv sync --locked
```

The GitHub Actions workflows run the same command, so they use exactly the versions in `uv.lock`.
Dependabot proposes updates to `uv.lock` weekly.

## Configuration

Set your Gemini API key in the environment before running the generators:

On PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

On Bash/Zsh:

```bash
export GEMINI_API_KEY="your_api_key_here"
```

## Usage

Run a single generator:

```bash
uv run python cli.py canada_news
uv run python cli.py cve_alerts
uv run python cli.py nasdaq_watch
```

Run multiple generators in one call:

```bash
uv run python cli.py ai cloud
uv run python cli.py canada_news cve_alerts
```

Run everything:

```bash
uv run python cli.py all
```

## Output behavior

Each generator performs the following workflow:

1. Loads recent topic history from `data/history.json`
2. Collects current data from feeds or APIs
3. Builds a prompt for Gemini
4. Saves the generated Markdown or report output
5. Appends a tracking entry to the topic history

Generated content is written to files such as:

- `canada_news.md`
- `cve_alerts.md`
- other report outputs depending on the generator

## Email schedule

`newsletter_scheduler.yml` checks every 30 minutes and starts the newsletters that are due, between 7:30 and 21:00 Toronto time. GitHub can delay or skip checks, so an email may arrive later than planned, but not at night. Change the times in `scheduler.py`.

| Time (Toronto) | Newsletter |
| --- | --- |
| 7:30 | Canada news (daily) |
| 10:00 | CVE alerts (daily) |
| 12:30 | Cloud (Mon), Network (Tue), CNCF (Wed), AI (Thu), Hardware (Fri), Electricity (Sat), Linux (Sun) |
| 14:30 | Canada and Quebec law (2nd of the month) |
| 16:30 | SQL (Mon), Bash (Wed), Python (Thu) |

## Testing

The project uses `unittest`-style tests in the `tests/` folder.

Run the suite with:

```bash
uv run python -m unittest discover -s tests
```

## Notes

- The repo is script-oriented rather than packaged as a library.
- Some generators rely on external live sources and may fail if a feed is unavailable or the API key is missing.
- `data/history.json` is the source of prior context for repeated AI-generated updates.

## Typical use cases

- Daily Canada/France/Europe news briefing
- Canadian law and regulation summaries
- Cloud, architecture, and technology note generation
- Security and CVE trending alerts
- Research and drafting support for technical content

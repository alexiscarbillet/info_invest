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
- `pokemon`
- `sql`
- `bash`
- `python`
- `linux`
- `canada_news`
- `canada_law_news`
- `cve_alerts`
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
│   ├── network.py
│   ├── pokemon.py
│   ├── python.py
│   └── sql.py
├── data/
│   └── history.json           # persisted topic history
├── tests/                     # unittest coverage for key generators
├── canada_news.md             # generated Canada briefing example
├── cve_alerts.md              # generated CVE alert example
├── migrate_to_json.py         # data migration helper
├── pokemon_packs.txt          # source data for Pokémon generator
└── README.md
```

## Prerequisites

- Python 3.9+
- A Gemini API key from Google AI Studio / Vertex-style access
- Internet access for RSS feeds and public source retrieval

## Installation

1. Clone the repository:

```bash
git clone <repo-url>
cd info_invest
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install requests google-genai
```

If you plan to run the test suite, also install:

```bash
pip install pytest
```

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
python cli.py canada_news
python cli.py cve_alerts
python cli.py canada_law_news
```

Run multiple generators in one call:

```bash
python cli.py ai architecture cloud
python cli.py canada_news cve_alerts
```

Run everything:

```bash
python cli.py all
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

## Testing

The project uses `unittest`-style tests in the `tests/` folder.

Run the suite with:

```bash
python -m unittest discover -s tests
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

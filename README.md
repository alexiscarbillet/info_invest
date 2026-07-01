# Info Invest: Consolidated Tech & Market Intelligence

Automated generation of technical deep dives and market analysis reports using AI (Gemini).

## 📋 Weekly Schedule

| Day | Time (UTC) | Generator | Report | Focus |
|-----|-----------|-----------|--------|-------|
| **Mon** | 7:00 | Cloud | `cloud_report.md` | AWS, GCP, Azure services & architecture |
| **Tue** | 7:00 | CVE/Security | `cve_report.md` | Security tools, penetration testing, exploits |
| **Tue** | 17:00 | AI | `ai_report.md` | AI/ML architectures, deep learning models |
| **Wed** | 7:00 | CNCF | `cncf_report.md` | Kubernetes & cloud-native ecosystem |
| **Thu** | 16:00 | Crypto | `weekly_crypto_newsletter.md` | Cryptocurrency market analysis & holdings |
| **Thu** | 17:00 | Architecture | `architecture_report.md` | Cloud architecture scenarios & design patterns |
| **Fri** | 7:00 | Hardware | `hardware_report.md` | CPUs, GPUs, storage fundamentals |
| **Fri** | 17:00 | Network | `network_report.md` | Network infrastructure & protocols |
| **Sat** | 7:00 | Electricity | `electricity_report.md` | Electronics & electrical engineering basics |
| **Sun** | 16:00 | Newsletter | `weekly_newsletter.md` | Stock market analysis & portfolio tracking |
| **1st of Month** | 9:00 | Pokémon | `pokemon_report.md` | TCG pack valuations & investment tracking |

## 🚀 Quick Start

### Generate Reports Locally

```bash
# Run a single topic
python cli.py ai                      # Generate AI report

# Run multiple topics
python cli.py cloud electricity pokemon

# Run all 11 generators
python cli.py all
```

### View Available Commands

```bash
python cli.py --help
```

## 📁 Project Structure

```
info_invest/
├── cli.py                           # Main CLI entry point
├── generators/                      # Generator modules
│   ├── base.py                      # Shared base class & data management
│   ├── ai.py, cloud.py, etc.        # 11 individual generators
│   └── __init__.py
├── data/
│   └── history.json                 # Consolidated history (all topics)
├── .github/workflows/               # GitHub Actions (11 scheduled workflows)
├── portfolio.txt                    # Stock portfolio (for newsletter)
├── portfolio_crypto.txt             # Crypto holdings (for crypto newsletter)
├── pokemon_packs.txt                # TCG collection (for pokemon report)
└── [generated reports]
    ├── ai_report.md
    ├── cloud_report.md
    ├── architecture_report.md
    ├── cncf_report.md
    ├── electricity_report.md
    ├── hardware_report.md
    ├── network_report.md
    ├── cve_report.md
    ├── weekly_newsletter.md
    ├── weekly_crypto_newsletter.md
    └── pokemon_report.md
```

## 📊 Data Storage

All history is consolidated in a single `data/history.json` file:

```json
{
  "ai": {
    "entries": ["TECH_ID: entry1", "TECH_ID: entry2", ...],
    "created_at": "2026-07-01T...",
    "updated_at": "2026-07-01T..."
  },
  "architecture": { ... },
  "cloud": { ... },
  ...
}
```

No scattered `.txt` files - just one clean JSON data store! ✅

## 🔧 Configuration

### Stock Portfolio
Edit `portfolio.txt` (one ticker per line):
```
AEHR
CLS
CNQ.TO
MU
...
```

### Crypto Portfolio
Edit `portfolio_crypto.txt` (one ticker per line):
```
BTC
ETH
SOL
...
```

### Pokémon Collection
Edit `pokemon_packs.txt` with your booster pack collection.

## 🤖 Generators

Each generator uses Gemini AI to create targeted reports:

| Generator | Purpose | Output |
|-----------|---------|--------|
| `ai.py` | Deep-dive into ML/AI architectures | `ai_report.md` |
| `architecture.py` | Cloud architecture scenarios | `architecture_report.md` |
| `cloud.py` | AWS/GCP/Azure service deep dives | `cloud_report.md` |
| `cncf.py` | CNCF project analysis | `cncf_report.md` |
| `crypto.py` | Cryptocurrency market & portfolio | `weekly_crypto_newsletter.md` |
| `cve.py` | Security & penetration testing | `cve_report.md` |
| `electricity.py` | Electronics & electrical engineering | `electricity_report.md` |
| `hardware.py` | Hardware components & computing | `hardware_report.md` |
| `network.py` | Network infrastructure & protocols | `network_report.md` |
| `newsletter.py` | Stock market & portfolio analysis | `weekly_newsletter.md` |
| `pokemon.py` | Pokémon TCG investment tracking | `pokemon_report.md` |

## 🔄 GitHub Actions

All 11 workflows run on their schedule using the unified CLI:

```yaml
- run: python cli.py ai        # Runs the AI generator
- run: python cli.py all       # Runs all generators
```

Workflows automatically:
- Generate reports
- Commit results to git
- Send email notifications
- Update `data/history.json`

## 📚 Documentation

- **[CONSOLIDATION_GUIDE.md](CONSOLIDATION_GUIDE.md)** — System overview & architecture
- **[WORKFLOWS_UPDATED.md](WORKFLOWS_UPDATED.md)** — Workflow details & schedules
- **[CONSOLIDATION_COMPLETE.md](CONSOLIDATION_COMPLETE.md)** — Complete migration summary

## 🛠️ Adding a New Generator

1. Create a new file in `generators/new_topic.py`:
```python
from .base import BaseGenerator

class NewGenerator(BaseGenerator):
    def __init__(self):
        super().__init__(topic="new_topic")
    
    def create_prompt(self, history: str) -> str:
        return f"Your prompt using {history}..."
    
    def process_response(self, response_text: str):
        # Save to file and history

def generate_new_topic():
    generator = NewGenerator()
    generator.generate()
```

2. Add to `generators/__init__.py`:
```python
from .new_topic import generate_new_topic
__all__ = [..., "generate_new_topic"]
```

3. Add to `cli.py` in `GENERATORS` dict:
```python
"new_topic": generate_new_topic,
```

4. Use: `python cli.py new_topic`

## 📋 Requirements

- Python 3.11+
- Google Gemini API key (set as `GEMINI_API_KEY` environment variable)
- Dependencies: `google-genai`, `requests`

## 🔐 Setup

```bash
# Set your API key
export GEMINI_API_KEY="your-gemini-api-key"

# Install dependencies
pip install google-genai requests

# Run generators
python cli.py all
```

## 📧 Email Notifications

GitHub Actions workflows send email reports automatically via Gmail SMTP.

**Required secrets** in GitHub repository settings:
- `GEMINI_API_KEY` — Gemini API key
- `EMAIL_USERNAME` — Gmail address
- `EMAIL_PASSWORD` — Gmail app password

## 📝 License

Your project - feel free to modify and extend!

---

**Last Updated**: July 1, 2026  
**System**: Consolidated & automated with unified CLI
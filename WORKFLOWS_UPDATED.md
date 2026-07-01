# GitHub Actions - Updated & Consolidated

## ✅ What Changed

All workflows have been updated to use the new `cli.py` instead of individual `generate_*.py` scripts.

### Before:
```yaml
- run: python generate_ai.py
- run: python generate_architecture.py
```

### After:
```yaml
- run: python cli.py ai
- run: python cli.py architecture
```

## Workflow Structure

### Individual Topic Workflows (All Active)
Each workflow runs on its specific schedule for targeted, distributed updates:

| Workflow | Schedule | Command | Report |
|----------|----------|---------|--------|
| `ai_news.yml` | Tuesday 17:00 UTC | `python cli.py ai` | `ai_report.md` |
| `architecture_news.yml` | Thursday 17:00 UTC | `python cli.py architecture` | `architecture_report.md` |
| `cloud_news.yml` | Monday 7:00 UTC | `python cli.py cloud` | `cloud_report.md` |
| `cncf_news.yml` | Wednesday 7:00 UTC | `python cli.py cncf` | `cncf_report.md` |
| `cve_news.yml` | Tuesday 7:00 UTC | `python cli.py cve` | `cve_report.md` |
| `electricity_news.yml` | Saturday 7:00 UTC | `python cli.py electricity` | `electricity_report.md` |
| `hardware_news.yml` | Friday 7:00 UTC | `python cli.py hardware` | `hardware_report.md` |
| `network_news.yml` | Friday 17:00 UTC | `python cli.py network` | `network_report.md` |
| `crypto_news.yml` | Thursday 16:00 UTC | `python cli.py crypto` | `weekly_crypto_newsletter.md` |
| `pokemon_monthly.yml` | 1st of month 9:00 UTC | `python cli.py pokemon` | `pokemon_report.md` |
| `weekly.yaml` | Sunday 16:00 UTC | `python cli.py newsletter` | `weekly_newsletter.md` |



## Key Improvements

### 1. **History File Management**
- ✅ Old: Committed individual `*_history.txt` files
- ✅ New: All history in `data/history.json` (single file commit)
- ✅ Cleaner git history (one JSON file instead of 10 text files)

### 2. **Report File Commits**
- ✅ All workflows now commit the `.md` report files (unchanged)
- ✅ Workflows also commit `data/history.json` (containing accumulated history)

### 3. **Consolidated Data**
All history is in one place:
```
data/history.json
├── ai
│   └── entries: [...]
├── architecture
│   └── entries: [...]
├── cloud
│   └── entries: [...]
└── ... (etc for all 11 topics)
```

### 4. **Email Updates**
Workflows still send targeted emails for each topic (unchanged). Optional: Use the daily digest for a single consolidated email.

---

## Usage

### Run Individual Topic Locally
```bash
python cli.py ai              # Runs just AI generator
python cli.py cloud cncf      # Runs cloud and CNCF
python cli.py all             # Runs all 11
```

### GitHub Actions

**Individual workflows** trigger on their assigned schedule and run specific generators, maintaining your original cron times.

---

## File Commit Changes

### Before:
Each workflow committed its history file:
- `architecture_history.txt`
- `cncf_history.txt`
- `cve_history.txt`
- etc. (10 files)

### After:
Each workflow commits:
- `*_report.md` (the generated report)
- `data/history.json` (consolidated history)

**Git log is now much cleaner** with fewer commit patterns.

---

## Data Persistence

All history is automatically persisted in `data/history.json` after each run:

```json
{
  "ai": {
    "entries": ["entry1", "entry2", ...],
    "created_at": "...",
    "updated_at": "..."
  },
  "architecture": { ... },
  ...
}
```

**No more scattered `.txt` files!** ✅

---

## Rollback (If Needed)

If you need to revert to old structure:
1. The old files are backed up in git history
2. Run `migrate_to_json.py` in reverse (would need custom script)
3. Or just restore from `git checkout HEAD~N -- generate_*.py *_history.txt`

But the new system is much better! 🚀

---

## Summary of Changes

| Generator scripts | 11 individual files | 1 CLI (`cli.py`) |
| History files | 10 `.txt` files | 1 `data/history.json` |
| Workflow commands | `python generate_*.py` | `python cli.py topic` |
| History commits | 10 files per day (max) | 1 JSON file per day |
| Git history | Cluttered | Clean |
| Cron schedules | Individual (unchanged) | Individual (unchanged) |

---

## Questions?

- **Where's my old history?** In `data/history.json`
- **Can I still run individual topics?** Yes! `python cli.py <topic>`
- **How do I add a new generator?** Create module in `generators/`, add to `__init__.py` and `cli.py`
- **Can I manually trigger workflows?** Yes, from GitHub Actions tab

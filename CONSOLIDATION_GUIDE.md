# Info Invest CLI - Consolidation Guide

## What Changed

Your project has been refactored from **11 separate Python scripts** with **10 separate history files** into:

### ✅ New Structure

```
info_invest/
├── cli.py                          # Main entry point (REPLACES individual generate_*.py)
├── generators/                     # All generator logic consolidated here
│   ├── __init__.py
│   ├── base.py                     # Shared base class & JSON data management
│   ├── ai.py
│   ├── architecture.py
│   ├── cloud.py
│   ├── cncf.py
│   ├── crypto.py
│   ├── cve.py
│   ├── electricity.py
│   ├── hardware.py
│   ├── network.py
│   ├── pokemon.py
│   └── newsletter.py
├── data/
│   └── history.json                # SINGLE FILE (replaced 10 .txt files) ✨
├── migrate_to_json.py              # One-time migration script
├── [old .txt files]                # Still exist (can backup/delete later)
└── [old generate_*.py files]       # Still exist (can delete - use cli.py instead)
```

## Data Storage

### Before (10 separate files):
```
ai_history.txt
architecture_history.txt
cloud_history.txt (called history.txt)
cncf_history.txt
cve_history.txt
electricity_history.txt
hardware_history.txt
network_history.txt
pokemon_history.txt
```

### After (1 consolidated JSON):
```json
{
  "ai": {
    "entries": [...],
    "created_at": "2026-07-01...",
    "updated_at": "2026-07-01..."
  },
  "architecture": { ... },
  "cloud": { ... },
  ...
}
```

**Benefits:**
- ✅ Single source of truth
- ✅ Easier to backup/sync
- ✅ Can add metadata easily
- ✅ Better for version control
- ✅ Structured queries possible

## Usage

### Run all generators:
```bash
python cli.py all
```

### Run specific generators:
```bash
python cli.py ai
python cli.py cloud newsletter
python cli.py architecture cncf crypto
```

### List all available generators:
```bash
python cli.py --help
```

## Migration

### Already Done ✅
```bash
python migrate_to_json.py
```
This command has already been run, converting all your historical data to `data/history.json`.

### Verify Migration:
```bash
cat data/history.json  # Or open in VS Code
```

### Cleanup (Optional):
```bash
# Backup old files (recommended)
mkdir _backup_txt_files
mv *.txt _backup_txt_files/
mv generate_*.py _backup_txt_files/

# Or just delete if you trust the JSON migration
rm *.txt
rm generate_*.py
```

## GitHub Actions Update

Your `.github/workflows/*.yml` files should be updated to use the new CLI:

### Before:
```yaml
- run: python generate_ai.py
- run: python generate_cloud.py
```

### After:
```yaml
- run: python cli.py ai
- run: python cli.py cloud
# Or run all at once:
- run: python cli.py all
```

Example updated workflow file:
```yaml
name: Generate Reports
on:
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install google-genai
      
      - name: Run all generators
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
        run: python cli.py all
      
      - name: Commit and push
        run: |
          git config user.name "bot"
          git config user.email "bot@example.com"
          git add -A
          git commit -m "Auto-generated reports $(date)"
          git push
```

## How It Works

1. **CLI Entry Point** (`cli.py`)
   - Accepts generator names as arguments
   - Routes to appropriate generator module
   - Handles errors and provides summary

2. **Generator Modules** (`generators/*.py`)
   - Each inherits from `BaseGenerator`
   - Implements topic-specific logic
   - Reads/writes data via `DataManager`

3. **Base Class** (`generators/base.py`)
   - Shared Gemini API client setup
   - JSON data reading/writing
   - Common generation workflow

4. **Data Manager** (in `base.py`)
   - Handles JSON file I/O
   - Manages `data/history.json`
   - Provides `load_history()` and `append_entry()` methods

## Key Features

✅ **Consolidated CLI**: One command to run any or all generators
✅ **JSON Data**: Single file instead of 10 text files
✅ **Modular Design**: Easy to add new generators
✅ **Type Safety**: Each generator has proper history extraction
✅ **Error Handling**: Graceful failures with detailed messages
✅ **Backward Compatible**: Old .txt files still work (can be deleted)

## Next Steps

1. **Update GitHub Actions** workflows (see examples above)
2. **Test locally**: `python cli.py all`
3. **Delete old files** (optional, after verifying everything works):
   ```bash
   rm generate_*.py
   rm *_history.txt
   ```

## Troubleshooting

### Q: Do I still need GEMINI_API_KEY environment variable?
**A:** Yes! The CLI needs it just like the old scripts:
```bash
export GEMINI_API_KEY="your-key-here"
python cli.py all
```

### Q: Where is my old history?
**A:** It's in `data/history.json`. You can view it:
```bash
python -c "import json; print(json.dumps(json.load(open('data/history.json')), indent=2))"
```

### Q: Can I run specific topics?
**A:** Yes!
```bash
python cli.py ai cloud pokemon        # Runs 3 generators
python cli.py all                      # Runs all 11
```

### Q: How do I add a new generator?
**A:** Create a new module in `generators/` that inherits from `BaseGenerator`, then add it to `__init__.py` and `GENERATORS` dict in `cli.py`.

---

**Questions?** Review the code in `generators/` - each is well-documented and only ~80-120 lines!

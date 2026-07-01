# Example: Updated GitHub Actions Workflow

This file shows how to update your existing `.github/workflows/*.yml` files to use the new CLI.

## Single Generator Example (ai_news.yml)

**Before:**
```yaml
      - name: Fetch and Generate AI Report
        uses: nick-fields/retry@v3
        with:
          timeout_minutes: 5
          max_attempts: 3
          command: python generate_ai.py
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
```

**After:**
```yaml
      - name: Fetch and Generate AI Report
        uses: nick-fields/retry@v3
        with:
          timeout_minutes: 5
          max_attempts: 3
          command: python cli.py ai
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
```

**What changed:**
- `python generate_ai.py` → `python cli.py ai`

---

## Multiple Generators in One Workflow (weekly.yaml)

If your `weekly.yaml` runs multiple generators:

**Before:**
```yaml
      - name: Run weekly generators
        run: |
          python generate_newsletter.py
          python generate_crypto.py
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
```

**After - Option 1 (Sequential):**
```yaml
      - name: Run weekly generators
        run: |
          python cli.py newsletter
          python cli.py crypto
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
```

**After - Option 2 (In one command):**
```yaml
      - name: Run weekly generators
        run: python cli.py newsletter crypto
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
```

---

## Complete Example: Updated ai_news.yml

```yaml
name: Weekly AI
on:
  schedule:
    - cron: '0 17 * * 2'  # Every Tuesday at 17:00 UTC (14:00 EST)
  workflow_dispatch:

jobs:
  ai_report:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - name: Checkout Repo
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install Dependencies
        run: pip install google-genai requests

      - name: Generate AI Report
        uses: nick-fields/retry@v3
        with:
          timeout_minutes: 5
          max_attempts: 3
          command: python cli.py ai
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}

      - name: Commit and push changes
        run: |
          git config user.name "AI Bot"
          git config user.email "ai-bot@example.com"
          git add -A
          git commit -m "Auto-generate: AI report updated on $(date)"
          git push
        continue-on-error: true
```

---

## Files to Update

Update these files in `.github/workflows/`:
- `ai_news.yml` → `python cli.py ai`
- `architecture_news.yml` → `python cli.py architecture`
- `cloud_news.yml` → `python cli.py cloud`
- `cncf_news.yml` → `python cli.py cncf`
- `crypto_news.yml` → `python cli.py crypto`
- `cve_news.yml` → `python cli.py cve`
- `electricity_news.yml` → `python cli.py electricity`
- `hardware_news.yml` → `python cli.py hardware`
- `network_news.yml` → `python cli.py network`
- `pokemon_monthly.yml` → `python cli.py pokemon`
- `weekly.yaml` → `python cli.py newsletter` (or add it to the multi-topic run)

---

## Optional: Unified Master Workflow

You could also consolidate to a single workflow that runs everything:

```yaml
name: Generate All Reports
on:
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight UTC
  workflow_dispatch:

jobs:
  generate_all:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - name: Checkout Repo
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install Dependencies
        run: pip install google-genai requests

      - name: Generate All Reports
        uses: nick-fields/retry@v3
        with:
          timeout_minutes: 15
          max_attempts: 3
          command: python cli.py all
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}

      - name: Commit and push
        run: |
          git config user.name "Bot"
          git config user.email "bot@example.com"
          git add -A
          git commit -m "Auto-generated reports (all) - $(date)"
          git push
        continue-on-error: true
```

---

## Summary

**Change in each workflow:**
```diff
- command: python generate_<topic>.py
+ command: python cli.py <topic>
```

Or run multiple at once:
```yaml
command: python cli.py topic1 topic2 topic3
```

Or run everything:
```yaml
command: python cli.py all
```

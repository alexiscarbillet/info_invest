import os
import datetime
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 1. Load History
history_path = "pokemon_history.txt"
if not os.path.exists(history_path):
    with open(history_path, "w") as f:
        f.write("Pokémon Pack Report History:\n")
with open(history_path, "r") as f:
    history_content = f.read()

# 2. Load Pokemon Packs from file
with open("pokemon_packs.txt", "r") as f:
    my_collection = f.read()

# Define discontinued info
discontinued_packs = """
- Sword & Shield Series (Ended production - May 2023)
- Battle Styles (Limited availability)
- Scarlet & Violet Base Set (Expected discontinuation: Q3 2026)
"""

# 3. Craft the Prompt for Pokemon Pack Analysis
today = datetime.date.today().strftime("%B %d, %Y")
prompt = f"""
You are a Pokémon trading card expert and investment analyst. 
Write a comprehensive monthly report analyzing Pokemon pack values and investment opportunities.

TODAY'S DATE: {today}

MY CURRENT COLLECTION:
{my_collection}

PACKS BEING DISCONTINUED/HARD TO FIND:
{discontinued_packs}

PREVIOUS REPORTS:
{history_content}

CREATE A DETAILED REPORT WITH:

1. **COLLECTION VALUE ANALYSIS**:
   - Look up CURRENT MARKET PRICES (as of {today}) for each pack/box in my collection
   - List each item with: Pack name, quantity, current market price per unit, total collection value
   - Estimate original purchase price and calculate ROI percentage for each
   - Identify which items have appreciated the most
   - Provide total portfolio value and overall ROI

2. **DISCONTINUED PACKS STATUS**:
   - Current market price trends for recently discontinued packs
   - Scarcity index (how hard to find each pack)
   - Price predictions for the next 3-6 months
   - Why collectors should hold vs. sell

3. **INVESTMENT RECOMMENDATIONS**:
   - 3-5 specific Pokemon pack recommendations to buy NOW for future profit
   - Include pack name, current market price, expected completion date, estimated appreciation timeline
   - Reasoning for each recommendation based on scarcity and collector demand
   - Price targets and sell recommendations

4. **MARKET INSIGHTS**:
   - Current Pokemon TCG market trends (as of {today})
   - Impact of new set releases on older pack values
   - Best time to buy vs. sell seasonal analysis

Use REAL, CURRENT market prices from reputable Pokemon TCG price guides and marketplaces (TCGPlayer, eBay, official Pokemon Center).
Format in professional Markdown with clear sections, bullet points, and bold highlights.
Include specific prices, percentages, and timelines where applicable.
"""

# 4. Generate and Save
response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
raw_text = response.text

with open("pokemon_report.md", "w") as f:
    f.write(f"# Pokémon Pack Investment Report\n\n")
    f.write(f"*Generated: {today}*\n\n")
    f.write(raw_text)

# 5. Update History
with open(history_path, "a") as f:
    f.write(f"- Monthly Report Generated ({today})\n")

print(f"Generated Pokemon pack investment report for {today}")

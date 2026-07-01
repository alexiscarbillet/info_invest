#!/usr/bin/env python3
"""
Migration script to convert existing .txt history files to consolidated data.json
Run this once to migrate all existing data.

Usage:
    python migrate_to_json.py
"""

import json
import os
from datetime import datetime

# Map old .txt files to topic names
HISTORY_FILES = {
    "ai_history.txt": "ai",
    "architecture_history.txt": "architecture",
    "history.txt": "cloud",  # Used by generate_cloud.py
    "cncf_history.txt": "cncf",
    "cve_history.txt": "cve",
    "electricity_history.txt": "electricity",
    "hardware_history.txt": "hardware",
    "network_history.txt": "network",
    "pokemon_history.txt": "pokemon",
}

DATA_FILE = "data/history.json"


def migrate():
    """Migrate all .txt files to data.json"""
    os.makedirs("data", exist_ok=True)
    
    # Initialize data structure
    data = {}
    
    for txt_file, topic in HISTORY_FILES.items():
        print(f"📖 Processing {txt_file}...")
        
        if os.path.exists(txt_file):
            with open(txt_file, "r", encoding="utf-8") as f:
                content = f.read().strip()
            
            # Parse entries (lines starting with "-")
            entries = []
            for line in content.split('\n'):
                line = line.strip()
                if line.startswith('-'):
                    entries.append(line[1:].strip())  # Remove leading "-"
                elif line and not line.startswith('History Log'):
                    # Include any non-header, non-empty lines
                    entries.append(line)
            
            data[topic] = {
                "entries": entries,
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat(),
                "migrated_from": txt_file,
                "entry_count": len(entries)
            }
            
            print(f"   ✅ Migrated {len(entries)} entries from {txt_file}")
        else:
            print(f"   ℹ️  {txt_file} not found (OK if this is first run)")
    
    # Save consolidated data
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    
    print(f"\n✅ Migration complete!")
    print(f"📁 Consolidated data saved to: {DATA_FILE}")
    print(f"\n📊 Summary:")
    for topic, info in data.items():
        print(f"   {topic}: {info['entry_count']} entries")
    
    print(f"\n💡 Next steps:")
    print(f"   1. Verify data.json looks correct")
    print(f"   2. Optionally backup old .txt files")
    print(f"   3. Use 'python cli.py <topic>' to generate reports (data persists in JSON)")


if __name__ == "__main__":
    migrate()

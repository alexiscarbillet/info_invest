#!/usr/bin/env python3
"""
Main CLI entry point for info_invest generators.
Consolidates all generator scripts into a single unified interface.

Usage:
    python cli.py ai                # Generate AI architecture report
    python cli.py architecture      # Generate cloud architecture report
    python cli.py cloud             # Generate cloud services report
    python cli.py cncf              # Generate CNCF project report
    python cli.py electricity       # Generate electricity guide
    python cli.py hardware          # Generate hardware guide
    python cli.py network           # Generate network guide
    python cli.py pokemon           # Generate pokemon investment report
    python cli.py sql               # Generate SQL tips
    python cli.py bash              # Generate Bash tips
    python cli.py python            # Generate Python tips
    python cli.py linux             # Generate Linux tips
    python cli.py nasdaq_watch      # Nasdaq-100: top 50 of the year, bottom 20 of the day
    python cli.py cve_alerts        # Check and alert for new CVEs in the homelab stack
    python cli.py all               # Run all generators sequentially
"""

import sys
import argparse
from generators import (
    generate_ai,
    generate_cloud,
    generate_cncf,
    generate_electricity,
    generate_hardware,
    generate_network,
    generate_pokemon,
    generate_sql,
    generate_bash,
    generate_python,
    generate_linux,
    generate_canada_news,
    generate_canada_law_news,
    generate_cve_alerts,
    generate_nasdaq_watch,
)


GENERATORS = {
    "ai": generate_ai,
    "cloud": generate_cloud,
    "cncf": generate_cncf,
    "electricity": generate_electricity,
    "hardware": generate_hardware,
    "network": generate_network,
    "pokemon": generate_pokemon,
    "sql": generate_sql,
    "bash": generate_bash,
    "python": generate_python,
    "linux": generate_linux,
    "canada_news": generate_canada_news,
    "canada_law_news": generate_canada_law_news,
    "cve_alerts": generate_cve_alerts,
    "nasdaq_watch": generate_nasdaq_watch,
}


def main():
    """Main CLI interface."""
    parser = argparse.ArgumentParser(
        description="Generate info_invest reports and newsletters",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py ai                # Generate AI report
  python cli.py all               # Generate all reports
  python cli.py ai architecture   # Generate AI and architecture reports
        """
    )
    
    parser.add_argument(
        "generators",
        nargs="+",
        help="Generator(s) to run: ai, architecture, cloud, cncf, electricity, hardware, network, pokemon, sql, bash, python, linux, canada_news, canada_law_news, cve_alerts, or 'all'",
    )
    
    args = parser.parse_args()
    
    # Expand "all" to all generators
    if args.generators == ["all"]:
        generators_to_run = list(GENERATORS.keys())
    else:
        generators_to_run = args.generators
    
    # Validate and run generators
    failed = []
    for gen_name in generators_to_run:
        if gen_name not in GENERATORS:
            print(f"[ERROR] Unknown generator: {gen_name}")
            failed.append(gen_name)
            continue
        
        try:
            print(f"\n{'='*50}")
            print(f"Running: {gen_name}")
            print(f"{'='*50}")
            GENERATORS[gen_name]()
        except Exception as e:
            print(f"[ERROR] Error generating {gen_name}: {e}")
            failed.append(gen_name)
    
    # Summary
    print(f"\n{'='*50}")
    if failed:
        print(f"[WARNING] {len(failed)} generator(s) failed:")
        for name in failed:
            print(f"   - {name}")
    else:
        print("[SUCCESS] All generators completed successfully!")
    print(f"{'='*50}\n")
    
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

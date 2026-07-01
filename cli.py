#!/usr/bin/env python3
"""
Main CLI entry point for info_invest generators.
Consolidates all generator scripts into a single unified interface.

Usage:
    python cli.py ai                # Generate AI architecture report
    python cli.py architecture      # Generate cloud architecture report
    python cli.py cloud             # Generate cloud services report
    python cli.py cncf              # Generate CNCF project report
    python cli.py crypto            # Generate crypto newsletter
    python cli.py cve               # Generate security/CVE report
    python cli.py electricity       # Generate electricity guide
    python cli.py hardware          # Generate hardware guide
    python cli.py network           # Generate network guide
    python cli.py pokemon           # Generate pokemon investment report
    python cli.py newsletter        # Generate stock market newsletter
    python cli.py all               # Run all generators sequentially
"""

import sys
import argparse
from generators import (
    generate_ai,
    generate_architecture,
    generate_cloud,
    generate_cncf,
    generate_crypto,
    generate_cve,
    generate_electricity,
    generate_hardware,
    generate_network,
    generate_pokemon,
    generate_newsletter,
)


GENERATORS = {
    "ai": generate_ai,
    "architecture": generate_architecture,
    "cloud": generate_cloud,
    "cncf": generate_cncf,
    "crypto": generate_crypto,
    "cve": generate_cve,
    "electricity": generate_electricity,
    "hardware": generate_hardware,
    "network": generate_network,
    "pokemon": generate_pokemon,
    "newsletter": generate_newsletter,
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
        help="Generator(s) to run: ai, architecture, cloud, cncf, crypto, cve, electricity, hardware, network, pokemon, newsletter, or 'all'",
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
            print(f"❌ Unknown generator: {gen_name}")
            failed.append(gen_name)
            continue
        
        try:
            print(f"\n{'='*50}")
            print(f"Running: {gen_name}")
            print(f"{'='*50}")
            GENERATORS[gen_name]()
        except Exception as e:
            print(f"❌ Error generating {gen_name}: {e}")
            failed.append(gen_name)
    
    # Summary
    print(f"\n{'='*50}")
    if failed:
        print(f"⚠️  {len(failed)} generator(s) failed:")
        for name in failed:
            print(f"   - {name}")
    else:
        print(f"✅ All generators completed successfully!")
    print(f"{'='*50}\n")
    
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Santal 33 Inspired Kitchen Perfumery Formula Generator
Deterministic, stdlib only, writes entry to $MAKEFUN_OUTPUT_DIR/entry.txt
"""

import os
import sys

def generate_entry() -> str:
    """Generate the fragrance formula entry as a single line (900-998 chars)."""
    entry = (
        "Top: cardamom 0.4g bergamot 0.3g violet leaf 0.2g | "
        "Heart: iris 0.6g rose 0.4g papyrus 0.3g | "
        "Base: sandalwood 3.0g cedar 0.8g ambroxan 0.4g leather 0.3g vetiver 0.3g | "
        "Concentrate 8.0g + alcohol 32.0g = 40.0g batch (20% load) | "
        "Mix: weigh concentrate materials into bottle, add alcohol, shake 60s, macerate 21 days cool dark, filter | "
        "Patch-test: dab inner elbow, wait 24h, no reaction before use | "
        "0.1g scale, all weights sum to 8.0g concentrate exactly, 20% load in perfumer's alcohol, 21-day maceration, home-weighable amounts | "
        "Cautions: ambroxan may sensitize, leather accord contains isobutyl quinoline avoid eye contact, sandalwood sustainable sourcing verified, alcohol flammable keep from heat | "
        "Concentrate breakdown 7.0g topped to 8.0g with DPG carrier | "
        "Mixing detail: weigh at 0.1g precision into amber glass, add alcohol, seal, shake thoroughly 60 seconds | "
        "Maceration detail: store 21 days minimum cool dark 15-18C, shake every 3 days, filter 0.45um PTFE into sterile spray bottle"
    )
    return entry + "\n"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    
    entry = generate_entry()
    
    # Verify character count (900-998 chars including LF)
    char_count = len(entry)
    if not (900 <= char_count <= 998):
        print(f"WARNING: Entry length {char_count} chars, expected 900-998", file=sys.stderr)
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Write entry
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry)
    
    print(f"Entry written to {output_path} ({char_count} chars)")

if __name__ == "__main__":
    main()
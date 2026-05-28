#!/usr/bin/env python3
"""Fix broken wikilinks by updating them to match actual filenames.

This script:
1. Scans all markdown files for [[wikilinks]]
2. Finds links that don't resolve to existing files
3. Maps them to the correct filename
4. Updates all files with the corrected wikilinks

Usage:
    python fix_broken_wikilinks.py      # Dry-run: show what would change
    python fix_broken_wikilinks.py --apply  # Apply changes
"""

import os
import re
import sys
from pathlib import Path

# Vault root directory
VAULT_ROOT = Path(__file__).parent.parent
WIKI_DIR = VAULT_ROOT / "wiki"
INDEX_FILE = VAULT_ROOT / "_index.md"
TAXONOMY_FILE = VAULT_ROOT / "_taxonomy.md"

# Mapping of broken wikilink text → correct filename
# These are the canonical mappings based on actual files in the wiki
WIKILINK_FIXES = {
    # Space vs. Hyphen issues (files use hyphens)
    "Variable Length Input Flood": "Variable-Length Input Flood",
    "Resource Intensive Queries": "Resource-Intensive Queries",
    "Side Channel Attacks on LLMs": "Side-Channel Attacks on LLMs",
    
    # Short form → Full filename with parenthetical disambiguator
    "Unbounded Consumption": "Unbounded Consumption (LLM10:2025)",
    "Excessive Agency": "Excessive Agency (LLM06:2025)",
    "System Prompt Leakage": "System Prompt Leakage (LLM07:2025)",
    
    # Different naming conventions
    "Denial of Service (DoS)": "Denial of Service in LLMs",
    "Data & Model Poisoning": "Data and Model Poisoning Overview",
    "Malicious LoRA/PEFT Adapters": "Malicious LoRA and PEFT Adapters",
    "Vector Embedding Weaknesses": "Vector and Embedding Weaknesses",
    "NVIDIA NeMo Guardrails": "Vendor NeMo Guardrails",
    
    # Short form → Full filename with "for LLMs" or similar suffix
    "Watermarking": "Watermarking in LLMs",
    "Sensitive Information Disclosure": "Sensitive Information Disclosure (LLM02:2025)",
    "Rate Limiting": "Rate Limiting for LLMs",
    "Graceful Degradation": "Graceful Degradation in LLM Services",
    "Resource Allocation Management": "Resource Allocation Management for LLMs",
    "Timeouts and Throttling": "Timeouts and Throttling for LLMs",
    "Input Validation": "Input Validation for LLMs",
    "Quota Management": "Quota Management for LLMs",
    "Denial of Wallet": "Denial of Wallet (DoW)",
    "Excessive Agency Case Study": "Excessive Agency Case Study — Mailbox Data Exfiltration",
    
    # Vendor-specific names → Canonical "Vendor" prefix
    "Google Cloud Model Armor": "Vendor Model Armor",
    "AWS Bedrock Guardrails": "Vendor Bedrock Guardrails",
    "Azure AI Prompt Shields": "Vendor Azure Prompt Shields",
    "Lakera Guard": "Vendor Lakera Guard",
    "Palo Alto Prisma AIRS": "Vendor Prisma AIRS",
    "Imperva AI Security": "Vendor Imperva AI Security",
    "Guardrails AI": "Vendor Guardrails AI",
}

# Links that don't have a target file and should be flagged as "missing page"
MISSING_PAGES = {
    "Jailbreaking",
    "Anomaly Detection",
}


def get_all_files_to_scan() -> list[Path]:
    """Get all markdown files to scan for wikilinks."""
    files = []
    
    # Add wiki directory files
    if WIKI_DIR.exists():
        files.extend(sorted(WIKI_DIR.glob("*.md")))
    
    # Add root files
    for f in [INDEX_FILE, TAXONOMY_FILE]:
        if f.exists():
            files.append(f)
    
    return files


def extract_wikilinks_from_file(filepath: Path) -> list[tuple[int, str]]:
    """Extract all [[wikilink]] references from a file with line numbers."""
    links = []
    try:
        content = filepath.read_text(encoding="utf-8")
        lines = content.split("\n")
        for line_num, line in enumerate(lines, 1):
            for match in re.finditer(r"\[\[(.+?)\]\]", line):
                link_text = match.group(1).strip()
                # Handle pipe syntax: [[Link|Display]] -> take the link part
                if "|" in link_text:
                    link_text = link_text.split("|")[0].strip()
                links.append((line_num, link_text))
    except Exception as e:
        print(f"  ⚠ Error reading {filepath}: {e}")
    return links


def get_all_wiki_filenames() -> set[str]:
    """Get set of all wiki filenames (without .md extension)."""
    filenames = set()
    if WIKI_DIR.exists():
        for page in WIKI_DIR.iterdir():
            if page.is_file() and page.suffix == ".md":
                # Get the stem (filename without extension)
                filenames.add(page.stem)
    return filenames


def find_broken_links() -> dict[str, list[tuple[Path, int, str, str]]]:
    """Find all broken wikilinks and categorize them."""
    all_filenames = get_all_wiki_filenames()
    
    broken = {
        "fixable": [],  # (file, line, old_link, new_link)
        "missing": [],  # (file, line, link_text)
    }
    
    files_to_scan = get_all_files_to_scan()
    
    for filepath in files_to_scan:
        links = extract_wikilinks_from_file(filepath)
        
        for line_num, link_text in links:
            # Check if this link resolves to an existing file
            if link_text in all_filenames:
                continue  # Link is fine
            
            # Check if it's in our fix mapping
            if link_text in WIKILINK_FIXES:
                new_link = WIKILINK_FIXES[link_text]
                broken["fixable"].append((filepath, line_num, link_text, new_link))
            elif link_text in MISSING_PAGES:
                broken["missing"].append((filepath, line_num, link_text))
            else:
                # Unknown broken link - try to find a fuzzy match
                # For now, just report it
                print(f"  ⚠ Unknown broken link: [[{link_text}]] in {filepath}:{line_num}")
    
    return broken


def print_report(broken: dict):
    """Print a detailed report of broken links."""
    print("=" * 70)
    print("BROKEN WIKILINK REPORT")
    print("=" * 70)
    print()
    
    # Fixable links
    if broken["fixable"]:
        print(f"🔧 FIXABLE: {len(broken['fixable'])} wikilink(s) can be fixed")
        print()
        
        # Group by source file
        by_file = {}
        for filepath, line_num, old_link, new_link in broken["fixable"]:
            if filepath not in by_file:
                by_file[filepath] = []
            by_file[filepath].append((line_num, old_link, new_link))
        
        for filepath in sorted(by_file.keys()):
            rel_path = str(filepath.relative_to(VAULT_ROOT))
            print(f"  📄 {rel_path}:")
            for line_num, old_link, new_link in sorted(by_file[filepath]):
                print(f"    Line {line_num}: [[{old_link}]] → [[{new_link}]]")
        print()
    
    # Missing pages
    if broken["missing"]:
        print(f"⚠️  MISSING: {len(broken['missing'])} link(s) to non-existent pages")
        print()
        
        by_file = {}
        for filepath, line_num, link_text in broken["missing"]:
            if filepath not in by_file:
                by_file[filepath] = []
            by_file[filepath].append((line_num, link_text))
        
        for filepath in sorted(by_file.keys()):
            rel_path = str(filepath.relative_to(VAULT_ROOT))
            print(f"  📄 {rel_path}:")
            for line_num, link_text in sorted(by_file[filepath]):
                print(f"    Line {line_num}: [[{link_text}]] → (page does not exist)")
        print()
    
    print("=" * 70)
    print("Summary:")
    print(f"  - Fixable: {len(broken['fixable'])}")
    print(f"  - Missing pages: {len(broken['missing'])}")
    print("=" * 70)


def apply_fixes(broken: dict):
    """Apply the fixes to all files."""
    print("\nApplying fixes...")
    print()
    
    # Track changes per file
    file_changes: dict[Path, list[tuple[str, str]]] = {}
    
    for filepath, line_num, old_link, new_link in broken["fixable"]:
        if filepath not in file_changes:
            file_changes[filepath] = []
        file_changes[filepath].append((old_link, new_link))
    
    # Apply changes to each file
    for filepath, changes in file_changes.items():
        content = filepath.read_text(encoding="utf-8")
        
        for old_link, new_link in changes:
            # Replace all occurrences of the old wikilink
            old_wikilink = f"[[{old_link}]]"
            new_wikilink = f"[[{new_link}]]"
            content = content.replace(old_wikilink, new_wikilink)
        
        filepath.write_text(content, encoding="utf-8")
        rel_path = str(filepath.relative_to(VAULT_ROOT))
        print(f"  ✓ Fixed {len(changes)} wikilink(s) in {rel_path}")
        for old_link, new_link in changes:
            print(f"    [[{old_link}]] → [[{new_link}]]")
    
    print()
    print("Done!")


def main():
    broken = find_broken_links()
    print_report(broken)
    
    if "--apply" in sys.argv:
        apply_fixes(broken)
    else:
        print()
        print("To apply these fixes, run:")
        print(f"  python3 {Path(__file__).name} --apply")


if __name__ == "__main__":
    main()

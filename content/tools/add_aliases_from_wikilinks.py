#!/usr/bin/env python3
"""Add aliases to wiki files based on how they're referenced via wikilinks.

This script scans all markdown files in the vault, extracts all [[wikilinks]],
and adds those link names as `aliases` in the frontmatter of the target files.

This solves the problem where wikilinks use title-case names like [[Rate Limiting for LLMs]]
but files are named in kebab-case like rate-limiting-llms.md.

Usage:
    python add_aliases_from_wikilinks.py      # Dry-run: show what would change
    python add_aliases_from_wikilinks.py --apply  # Apply changes
"""

import os
import re
import sys
import yaml
from pathlib import Path
from collections import defaultdict
from difflib import unified_diff

# Vault root directory
VAULT_ROOT = Path(__file__).parent.parent
WIKI_DIR = VAULT_ROOT / "wiki"

# Files to scan (in addition to wiki/)
OTHER_MD_FILES = [
    VAULT_ROOT / "_index.md",
]


def read_frontmatter(filepath: Path) -> dict:
    """Extract frontmatter from a markdown file."""
    content = filepath.read_text(encoding="utf-8")
    if not content.startswith("---"):
        return {}
    try:
        end_idx = content.index("---", 3)
        frontmatter_str = content[3:end_idx]
        return yaml.safe_load(frontmatter_str) or {}
    except (ValueError, yaml.YAMLError):
        return {}


def extract_wikilinks_from_file(filepath: Path) -> list[str]:
    """Extract all unique [[wikilink]] references from a file."""
    links: list[str] = []
    try:
        content = filepath.read_text(encoding="utf-8")
        # Find all wikilinks: [[Link Text]] or [[Link Text|Alias]]
        for match in re.finditer(r"\[\[(.+?)\]\]", content):
            link_text = match.group(1).strip()
            # Handle pipe syntax: [[Link|Display]] -> take the link part
            if "|" in link_text:
                link_text = link_text.split("|")[0].strip()
            links.append(link_text)
    except Exception as e:
        print(f"  ⚠ Error reading {filepath}: {e}")
    return links


def get_all_files_to_scan() -> list[Path]:
    """Get all markdown files to scan for wikilinks."""
    files = list(OTHER_MD_FILES)
    if WIKI_DIR.exists():
        files.extend(sorted(WIKI_DIR.glob("*.md")))
    return files


def title_to_filename(title: str) -> str:
    """Convert a wikilink title to expected filename (kebab-case)."""
    # Remove common suffixes that don't map to filenames
    cleaned = title.rstrip(")")
    # Replace common patterns
    cleaned = cleaned.replace("(LLM10:2025)", "")
    cleaned = cleaned.replace("(LLM09:2025)", "")
    cleaned = cleaned.replace("(LLM08:2025)", "")
    cleaned = cleaned.replace("(LLM07:2025)", "")
    cleaned = cleaned.replace("(LLM06:2025)", "")
    cleaned = cleaned.replace("(LLM05:2025)", "")
    cleaned = cleaned.replace("(LLM04:2025)", "")
    cleaned = cleaned.replace("(LLM03:2025)", "")
    cleaned = cleaned.replace("(LLM02:2025)", "")
    cleaned = cleaned.replace("(LLM01:2025)", "")
    cleaned = cleaned.strip()
    
    # Convert to kebab-case
    filename = cleaned.lower().replace(" ", "-")
    # Remove any remaining special characters
    filename = re.sub(r"[^a-z0-9-]", "", filename)
    # Clean up multiple dashes
    filename = re.sub(r"-+", "-", filename)
    return filename + ".md"


def build_file_lookup() -> dict[str, Path]:
    """Build a mapping of filename -> filepath for all wiki pages."""
    lookup: dict[str, Path] = {}
    if WIKI_DIR.exists():
        for page in WIKI_DIR.iterdir():
            if page.is_file() and page.suffix == ".md":
                lookup[page.name] = page
    return lookup


def fuzzy_match_filename(link_title: str, files_lookup: dict[str, Path]) -> Path | None:
    """Try to find a file that matches a wikilink title."""
    expected_file = title_to_filename(link_title)
    
    # Exact match
    if expected_file in files_lookup:
        return files_lookup[expected_file]
    
    # Case-insensitive match
    for filename in files_lookup:
        if filename.lower() == expected_file.lower():
            return files_lookup[filename]
    
    # Partial match: check if title matches frontmatter title
    title_lower = link_title.lower()
    for filename, filepath in files_lookup.items():
        fm = read_frontmatter(filepath)
        if "title" in fm:
            fm_title = fm["title"].lower()
            # Direct match
            if fm_title == title_lower:
                return filepath
            # Partial match: title contains the link text or vice versa
            if title_lower in fm_title or fm_title in title_lower:
                return filepath
    
    return None


def compute_aliases_needed() -> dict[str, set[str]]:
    """Compute which aliases need to be added to which files.
    
    Returns:
        Dict of filepath -> set of aliases to add
    """
    files_lookup = build_file_lookup()
    aliases_needed: dict[str, set[str]] = defaultdict(set)
    unresolved_links: list[tuple[str, int, str]] = []
    
    all_files = get_all_files_to_scan()
    
    for filepath in all_files:
        if not filepath.exists():
            continue
        
        links = extract_wikilinks_from_file(filepath)
        for link_title in links:
            target_file = fuzzy_match_filename(link_title, files_lookup)
            if target_file:
                aliases_needed[str(target_file)].add(link_title)
            else:
                # Track unresolved links for reporting
                line_num = 0
                content = filepath.read_text(encoding="utf-8")
                for i, line in enumerate(content.split("\n"), 1):
                    if f"[[{link_title}]]" in line:
                        line_num = i
                        break
                unresolved_links.append((str(filepath), line_num, link_title))
    
    return dict(aliases_needed), unresolved_links


def read_existing_aliases(filepath: Path) -> set[str]:
    """Read existing aliases from frontmatter."""
    fm = read_frontmatter(filepath)
    aliases = fm.get("aliases", [])
    if isinstance(aliases, str):
        return {aliases}
    return set(aliases)


def generate_diff(filepath: str, existing_aliases: set[str], new_aliases: set[str]) -> str:
    """Generate a diff showing the frontmatter change."""
    filepath_obj = Path(filepath)
    content = filepath_obj.read_text(encoding="utf-8")
    
    # Read current frontmatter
    fm = read_frontmatter(filepath_obj)
    current_aliases = fm.get("aliases", [])
    if isinstance(current_aliases, str):
        current_aliases = [current_aliases]
    
    # Build new frontmatter with added aliases
    # Combine existing aliases with new ones
    all_aliases = sorted(set(current_aliases) | new_aliases)
    
    if not all_aliases:
        return ""
    
    # Reconstruct frontmatter
    new_fm = dict(fm)
    new_fm["aliases"] = all_aliases
    
    # Write frontmatter to string
    fm_str = yaml.dump(new_fm, default_flow_style=False, sort_keys=False, allow_unicode=True)
    
    # Find frontmatter boundaries
    if content.startswith("---"):
        end_idx = content.index("---", 3)
        old_frontmatter = content[:end_idx + 3]
        rest = content[end_idx + 3:]
        
        new_content = "---\n" + fm_str.rstrip() + "\n---\n" + rest
        return new_content
    
    return ""


def print_preview(aliases_needed: dict[str, set[str]], unresolved: list[tuple[str, int, str]]):
    """Print a detailed preview of what would change."""
    print("=" * 70)
    print("ALIAS GENERATION PREVIEW")
    print("=" * 70)
    print()
    print("This script will add 'aliases' to frontmatter so that wikilinks like")
    print("[[Rate Limiting for LLMs]] resolve to files named rate-limiting-llms.md")
    print()
    
    if not aliases_needed:
        print("✓ No alias changes needed. All wikilinks resolve correctly.")
        return
    
    print(f"Files that need aliases added: {len(aliases_needed)}")
    print()
    
    for filepath in sorted(aliases_needed.keys()):
        aliases = aliases_needed[filepath]
        filepath_obj = Path(filepath)
        existing = read_existing_aliases(filepath_obj)
        
        # Only show new aliases (not already present)
        new_aliases = aliases - existing
        
        if not new_aliases:
            continue
        
        print(f"📄 {filepath}")
        print(f"   Current aliases: {sorted(existing) if existing else '(none)'}")
        print(f"   Aliases to ADD ({len(new_aliases)}): {sorted(new_aliases)}")
        
        # Show where these aliases are linked FROM
        print(f"   Referenced from:")
        all_files = get_all_files_to_scan()
        for ref_file in all_files:
            if not ref_file.exists():
                continue
            links = extract_wikilinks_from_file(ref_file)
            for link in links:
                if link in new_aliases:
                    rel_path = str(ref_file.relative_to(VAULT_ROOT))
                    print(f"     → {rel_path}: [[{link}]]")
        print()
    
    if unresolved:
        print("=" * 70)
        print("⚠ UNRESOLVED WIKILINKS (no matching file found)")
        print("=" * 70)
        print()
        for source_file, line_num, link_title in unresolved:
            print(f"  {source_file}:{line_num} → [[{link_title}]]")
        print()
    
    print("=" * 70)
    print("To apply these changes, run:")
    print(f"  python {Path(__file__).name} --apply")
    print("=" * 70)


def apply_changes(aliases_needed: dict[str, set[str]]):
    """Apply the alias changes to files."""
    print("Applying alias changes...")
    print()
    
    for filepath in sorted(aliases_needed.keys()):
        aliases = aliases_needed[filepath]
        filepath_obj = Path(filepath)
        existing = read_existing_aliases(filepath_obj)
        
        # Only add new aliases
        new_aliases = aliases - existing
        if not new_aliases:
            continue
        
        # Read current content
        content = filepath_obj.read_text(encoding="utf-8")
        fm = read_frontmatter(filepath_obj)
        
        # Update aliases
        current_aliases = fm.get("aliases", [])
        if isinstance(current_aliases, str):
            current_aliases = [current_aliases]
        
        all_aliases = sorted(set(current_aliases) | new_aliases)
        fm["aliases"] = all_aliases
        
        # Rebuild frontmatter
        fm_str = yaml.dump(fm, default_flow_style=False, sort_keys=False, allow_unicode=True)
        
        # Replace old frontmatter
        if content.startswith("---"):
            end_idx = content.index("---", 3)
            old_frontmatter = content[:end_idx + 3]
            rest = content[end_idx + 3:]
            
            new_content = "---\n" + fm_str.rstrip() + "\n---\n" + rest
            filepath_obj.write_text(new_content, encoding="utf-8")
            
        print(f"  ✓ Updated: {filepath}")
        print(f"    Added {len(new_aliases)} alias(es): {sorted(new_aliases)}")
    
    print()
    print("Done!")


def main():
    apply = "--apply" in sys.argv
    
    aliases_needed, unresolved = compute_aliases_needed()
    
    if not apply:
        print_preview(aliases_needed, unresolved)
    else:
        apply_changes(aliases_needed)
        
        # Show unresolved
        if unresolved:
            print()
            print("⚠ Still unresolved wikilinks:")
            for source_file, line_num, link_title in unresolved:
                print(f"  {source_file}:{line_num} → [[{link_title}]]")


if __name__ == "__main__":
    main()

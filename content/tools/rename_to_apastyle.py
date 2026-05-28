#!/usr/bin/env python3
"""Rename wiki files from kebab-case to APA-style (Title Case) filenames.

This script fixes the mismatch between kebab-case filenames and APA-style wikilinks.

Current state (broken):
    File: wiki/prompt-injection.md
    Wikilink: [[Prompt Injection]]  ← Obsidian can't resolve this

After rename (fixed):
    File: wiki/Prompt Injection.md
    Wikilink: [[Prompt Injection]]  ← Obsidian resolves this!

The script:
1. Reads frontmatter `title` from each wiki file
2. Renames the file to match the title (e.g., `Prompt Injection.md`)
3. Updates ALL wikilinks across the vault to use the new filenames
4. Adds the old kebab-case name as an alias in frontmatter for backward compatibility

Usage:
    python rename_to_apastyle.py       # Dry-run: show what would change
    python rename_to_apastyle.py --apply  # Actually rename files
"""

import os
import re
import sys
import yaml
from pathlib import Path
from collections import defaultdict

# Vault root directory
VAULT_ROOT = Path(__file__).parent.parent
WIKI_DIR = VAULT_ROOT / "wiki"

# Files to scan for wikilinks (outside wiki/)
OTHER_MD_FILES = [
    VAULT_ROOT / "_index.md",
    VAULT_ROOT / "_taxonomy.md",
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


def extract_wikilinks_from_file(filepath: Path) -> list[tuple[int, str]]:
    """Extract all [[wikilink]] references from a file with line numbers."""
    links: list[tuple[int, str]] = []
    try:
        content = filepath.read_text(encoding="utf-8")
        for i, line in enumerate(content.split("\n"), 1):
            for match in re.finditer(r"\[\[(.+?)\]\]", line):
                link_text = match.group(1).strip()
                # Handle pipe syntax: [[Link|Display]] -> take the link part
                if "|" in link_text:
                    link_text = link_text.split("|")[0].strip()
                links.append((i, link_text))
    except Exception as e:
        print(f"  ⚠ Error reading {filepath}: {e}")
    return links


def get_all_md_files() -> list[Path]:
    """Get all markdown files in the vault."""
    files = list(WIKI_DIR.glob("*.md"))
    for other in OTHER_MD_FILES:
        if other.exists():
            files.append(other)
    return sorted(files)


def sanitize_filename(title: str) -> str:
    """Sanitize a title for use as a filename.

    Obsidian supports spaces in filenames, which is what we want here.
    Keep the title as-is since Obsidian handles spaces, parentheses, etc.
    """
    filename = title.strip()
    return filename


def compute_rename_plan() -> dict[str, dict]:
    """Compute the rename plan for all wiki files.

    Returns:
        Dict of old_filename -> {new_filename, title, filepath}
    """
    plan: dict[str, dict] = {}

    if not WIKI_DIR.exists():
        print(f"❌ Wiki directory not found: {WIKI_DIR}")
        return plan

    for page in sorted(WIKI_DIR.iterdir()):
        if not page.is_file() or page.suffix != ".md":
            continue

        fm = read_frontmatter(page)
        title = fm.get("title", None)

        if not title:
            print(f"  ⚠ No title in frontmatter: {page.name}")
            # Skip files without titles
            continue

        new_filename = sanitize_filename(title) + ".md"

        plan[page.name] = {
            "new_filename": new_filename,
            "title": title,
            "filepath": page,
            "current_aliases": fm.get("aliases", []),
            "tags": fm.get("tags", []),
        }

    return plan


def find_all_wikilink_references() -> dict[str, list[tuple[Path, int]]]:
    """Find all wikilink references across the vault.

    Returns:
        Dict of wikilink_text -> [(filepath, line_num)]
    """
    link_map: dict[str, list[tuple[Path, int]]] = defaultdict(list)

    all_files = get_all_md_files()

    for filepath in all_files:
        if not filepath.exists():
            continue

        links = extract_wikilinks_from_file(filepath)
        for line_num, link_text in links:
            link_map[link_text].append((filepath, line_num))

    return dict(link_map)


def resolve_wikilink_to_file(link_title: str, rename_plan: dict) -> str | None:
    """Resolve a wikilink title to the new filename it should point to.

    Uses fuzzy matching to find the best match.
    """
    # Exact match
    for old_name, info in rename_plan.items():
        if info["title"] == link_title:
            return info["new_filename"]

    # Prefix match: wikilink is a prefix of the title
    for old_name, info in rename_plan.items():
        if info["title"].startswith(link_title):
            return info["new_filename"]

    # Check aliases
    for old_name, info in rename_plan.items():
        for alias in info.get("current_aliases", []):
            if isinstance(alias, str) and alias == link_title:
                return info["new_filename"]

    return None


def apply_renames(rename_plan: dict[str, dict]) -> dict[str, str]:
    """Perform the actual file renames. Returns mapping of old -> new paths."""
    renames: dict[str, str] = {}

    for old_name, info in sorted(rename_plan.items()):
        new_name = info["new_filename"]

        if old_name == new_name:
            continue  # No change needed

        old_path = info["filepath"]
        new_path = WIKI_DIR / new_name

        # Rename the file
        old_path.rename(new_path)
        renames[old_name] = new_name
        print(f"  ✓ Renamed: {old_name} -> {new_name}")

    return renames


def update_wikilinks_in_file(filepath: Path, old_files: set[str], new_files: set[str]):
    """Update wikilinks in a file to use new filenames.

    Args:
        filepath: The file to update
        old_files: Set of old (kebab-case) filenames
        new_files: Set of new (APA-style) filenames
    """
    content = filepath.read_text(encoding="utf-8")
    original_content = content

    # Build a mapping of kebab-case names to APA-style names
    kebab_map: dict[str, str] = {}
    for old_name in old_files:
        kebab_base = old_name.removesuffix(".md")
        # Find the matching new name
        for new_name in new_files:
            new_base = new_name.removesuffix(".md")
            # Check if the kebab name (lowercase, no spaces) matches the new name
            kebab_from_new = new_base.lower().replace(" ", "-").replace("/", "-").replace("(", "-").replace(")", "").replace("&", "").replace(";", "").replace(",", "")
            if kebab_base == kebab_from_new or kebab_base.replace("-", "") == kebab_from_new.replace("-", "").replace(" ", ""):
                kebab_map[kebab_base] = new_base

    # Replace kebab-case wikilinks with APA-style
    # Pattern: [[some-kebab-name]] -> [[Some Title Case Name]]
    def replace_kebab_link(match):
        link_text = match.group(1)
        if link_text in kebab_map:
            return f"[[{kebab_map[link_text]}]]"
        return match.group(0)

    # Match wikilinks that are purely lowercase with hyphens (kebab-case)
    content = re.sub(
        r"\[\[([a-z][a-z0-9-]+(?:-[a-z0-9]+)*)\]\]",
        replace_kebab_link,
        content
    )

    if content != original_content:
        filepath.write_text(content, encoding="utf-8")
        return True
    return False


def update_wikilinks_across_vault(rename_plan: dict[str, dict]):
    """Update wikilinks across the vault to reference new filenames."""
    all_files = get_all_md_files()
    modified = []

    old_files = set(rename_plan.keys())
    new_files = set(info["new_filename"] for info in rename_plan.values())

    for filepath in all_files:
        if not filepath.exists():
            continue

        if update_wikilinks_in_file(filepath, old_files, new_files):
            modified.append(filepath)

    return modified


def update_frontmatter_aliases(rename_plan: dict[str, dict]):
    """Update frontmatter to include kebab-case names as aliases."""
    files_modified = []

    # Build mapping of old filenames to their info
    for old_name, info in sorted(rename_plan.items()):
        new_name = info["new_filename"]
        if old_name == new_name:
            continue  # No change needed

        filepath = WIKI_DIR / new_name  # File is now at new location

        # Read current frontmatter
        fm = read_frontmatter(filepath)

        # Get existing aliases
        current_aliases = fm.get("aliases", [])
        if isinstance(current_aliases, str):
            current_aliases = [current_aliases]

        # Create kebab-case alias (lowercase with hyphens)
        title = info["title"]
        kebab_alias = title.lower().replace(" ", "-").replace("(", "").replace(")", "").replace("&", "").replace("/", "").replace(";", "").replace(",", "").replace("\u2014", "")

        # Clean up the kebab alias
        kebab_alias = re.sub(r"[^a-z0-9-]", "", kebab_alias)
        kebab_alias = re.sub(r"-+", "-", kebab_alias).strip("-")

        # Add as alias if not already present
        if kebab_alias not in current_aliases:
            current_aliases.append(kebab_alias)

        fm["aliases"] = sorted(set(current_aliases))

        # Read full content
        content = filepath.read_text(encoding="utf-8")

        # Find frontmatter boundaries
        if content.startswith("---"):
            end_idx = content.index("---", 3)
            rest = content[end_idx + 3:]

            # Write new frontmatter
            fm_str = yaml.dump(fm, default_flow_style=False, sort_keys=False, allow_unicode=True)
            new_content = "---\n" + fm_str.rstrip() + "\n---\n" + rest

            filepath.write_text(new_content, encoding="utf-8")
            files_modified.append(filepath)
            print(f"  ✓ Updated frontmatter aliases: {new_name}")

    return files_modified


def print_preview(rename_plan: dict[str, dict]):
    """Print a detailed preview of what would change."""
    total = len(rename_plan)
    renames = sum(1 for old, info in rename_plan.items() if old != info["new_filename"])

    print("=" * 70)
    print("WIKI FILE RENAMES: KEBAB-CASE → APA-STYLE (TITLE CASE)")
    print("=" * 70)
    print()
    print(f"Total wiki files: {total}")
    print(f"Files that need renaming: {renames}")
    print()

    if renames == 0:
        print("✓ All filenames already match APA-style. No changes needed.")
        return

    print("Files to rename:")
    print("-" * 70)

    for old_name, info in sorted(rename_plan.items()):
        new_name = info["new_filename"]
        title = info["title"]

        if old_name == new_name:
            status = "✓ (already correct)"
        else:
            status = "🔄 rename needed"

        print(f"  {old_name}")
        print(f"    → {new_name}")
        print(f"    Title: {title}")
        print(f"    Status: {status}")

        # Show aliases
        aliases = info["current_aliases"]
        if aliases:
            print(f"    Current aliases: {aliases}")
        print()

    # Show wikilink analysis
    print("=" * 70)
    print("WIKILINK ANALYSIS")
    print("=" * 70)
    print()

    link_map = find_all_wikilink_references()
    resolved = 0
    unresolved = 0

    for link_text, references in sorted(link_map.items()):
        target = resolve_wikilink_to_file(link_text, rename_plan)
        if target:
            resolved += 1
        else:
            unresolved += 1
            print(f"  ⚠ Unresolved: [[{link_text}]]")
            for filepath, line_num in references[:3]:
                rel = filepath.relative_to(VAULT_ROOT)
                print(f"    → {rel}:{line_num}")

    print()
    print(f"  Resolved wikilinks: {resolved}")
    print(f"  Unresolved wikilinks: {unresolved}")

    print()
    print("=" * 70)
    print("ACTIONS SUMMARY")
    print("=" * 70)
    print()
    print("  1. Rename files from kebab-case to APA-style (matching frontmatter titles)")
    print("  2. Update wikilinks across the vault to reference new filenames")
    print("  3. Add kebab-case names as aliases in frontmatter for backward compatibility")
    print()
    print(f"To apply these changes, run:")
    print(f"  python {Path(__file__).name} --apply")
    print("=" * 70)


def apply_all(rename_plan: dict[str, dict]):
    """Apply all changes: renames, wikilink updates, and frontmatter updates."""
    print("Applying changes...")
    print()

    # Step 1: Rename files
    print("Step 1/3: Renaming files...")
    renames = apply_renames(rename_plan)
    print()

    # Step 2: Update wikilinks across the vault
    print("Step 2/3: Updating wikilinks across the vault...")
    modified = update_wikilinks_across_vault(rename_plan)
    print(f"  Modified {len(modified)} file(s)")
    print()

    # Step 3: Update frontmatter aliases
    print("Step 3/3: Updating frontmatter aliases...")
    alias_modified = update_frontmatter_aliases(rename_plan)
    print(f"  Updated {len(alias_modified)} file(s)")
    print()

    print("Done! All files renamed and wikilinks updated.")


def main():
    dry_run = "--apply" not in sys.argv

    rename_plan = compute_rename_plan()

    if not rename_plan:
        print("No wiki files found in:", WIKI_DIR)
        return

    if dry_run:
        print_preview(rename_plan)
    else:
        apply_all(rename_plan)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Find wikilinks that point to non-existent pages.

Also finds links with inconsistent casing or naming.
With APA-style filenames, this uses fuzzy matching for prefix-based wikilinks.
"""

import os
import re
import sys
from pathlib import Path

# Wiki root directory
WIKI_ROOT = Path(__file__).parent.parent
WIKI_DIR = WIKI_ROOT / "wiki"
INDEX_FILE = WIKI_ROOT / "_index.md"


def get_all_wiki_pages() -> dict[str, str]:
    """Get all wiki pages with filename -> title mapping.

    Returns:
        Dict of filename -> frontmatter title (or derived title)
    """
    pages = {}
    if not WIKI_DIR.exists():
        return pages

    for page in WIKI_DIR.iterdir():
        if page.is_file() and page.suffix == ".md":
            # Try to extract title from frontmatter
            try:
                content = page.read_text(encoding="utf-8")
                if content.startswith("---"):
                    end_idx = content.index("---", 3)
                    frontmatter_str = content[3:end_idx]
                    try:
                        import yaml
                        frontmatter = yaml.safe_load(frontmatter_str)
                        if frontmatter and "title" in frontmatter:
                            pages[page.name] = frontmatter["title"]
                            continue
                    except (yaml.YAMLError, ImportError):
                        pass

                # Fallback: derive title from filename
                title = page.stem.replace("-", " ").title()
                pages[page.name] = title
            except Exception:
                pages[page.name] = page.stem
    return pages


def extract_wikilinks_from_file(filepath: Path) -> list[tuple[str, int]]:
    """Extract all [[wikilink]] references from a file with line numbers."""
    links = []
    try:
        content = filepath.read_text(encoding="utf-8")
        lines = content.split("\n")
        for line_num, line in enumerate(lines, 1):
            # Find all wikilinks in this line
            for match in re.finditer(r"\[\[(.+?)\]\]", line):
                link_title = match.group(1).strip()
                links.append((link_title, line_num))
    except Exception as e:
        print(f"  ⚠ Error reading {filepath}: {e}")
    return links


def title_to_filename(title: str) -> str:
    """Convert a wikilink title to expected filename.

    With APA-style filenames, the wikilink title IS the filename
    (just add .md). So [[Prompt Injection]] maps to Prompt Injection.md
    """
    return title + ".md"


def fuzzy_match_wikilink(link_title: str, all_pages: dict[str, str]) -> str | None:
    """Try to fuzzy-match a wikilink title to a filename.

    Handles cases like:
    - [[Unbounded Consumption]] → Unbounded Consumption (LLM10:2025).md (prefix match)
    - [[Rate Limiting]] → Rate Limiting for LLMs.md (prefix match)
    - [[Denial of Wallet]] → Denial of Wallet (DoW).md (prefix match)
    - [[Excessive Agency]] → Excessive Agency (LLM06:2025).md (prefix match)
    """
    candidates: list[str] = []

    for fname, title in all_pages.items():
        # Direct match
        if title == link_title:
            return fname

        # Prefix match: wikilink is a prefix of the title
        if title.startswith(link_title):
            candidates.append(fname)

    # Also check if the link title starts with the filename title
    for fname, title in all_pages.items():
        if link_title.startswith(title):
            candidates.append(fname)

    if len(candidates) == 1:
        return candidates[0]

    # If multiple matches, return None (ambiguous)
    return None


def find_broken_links() -> list[tuple[str, int, str, str]]:
    """Find all broken wikilinks.

    With APA-style filenames, wikilink titles map directly to filenames.
    [[Prompt Injection]] → Prompt Injection.md

    Fuzzy matching handles prefix-based wikilinks:
    [[Unbounded Consumption]] → Unbounded Consumption (LLM10:2025).md

    Returns:
        List of (source_file, line_number, link_title, reason)
    """
    all_pages = get_all_wiki_pages()
    filename_set = set(all_pages.keys())

    broken = []

    def check_link(link_title: str, source_file: str, line_num: int):
        """Check if a wikilink resolves to an existing file."""
        expected_file = title_to_filename(link_title)

        # 1. Exact match
        if expected_file in filename_set:
            return

        # 2. Fuzzy match (prefix-based)
        fuzzy_match = fuzzy_match_wikilink(link_title, all_pages)
        if fuzzy_match:
            return  # Resolved via fuzzy match

        # 3. Check for case-insensitive match
        for existing_file in filename_set:
            if existing_file.lower() == expected_file.lower():
                broken.append((
                    source_file, line_num, link_title,
                    f"Casing mismatch (expected: {existing_file})"
                ))
                return

        # 4. Truly broken
        broken.append((source_file, line_num, link_title, "No matching file"))

    # Check _index.md
    if INDEX_FILE.exists():
        links = extract_wikilinks_from_file(INDEX_FILE)
        for link_title, line_num in links:
            check_link(link_title, "_index.md", line_num)

    # Check all wiki pages
    for page in WIKI_DIR.iterdir():
        if page.is_file() and page.suffix == ".md":
            links = extract_wikilinks_from_file(page)
            for link_title, line_num in links:
                check_link(link_title, page.name, line_num)

    return broken


def main():
    print("Checking for broken wikilinks...")
    print(f"Wiki directory: {WIKI_DIR}")
    print()

    all_pages = get_all_wiki_pages()
    print(f"Total wiki pages: {len(all_pages)}")
    print()

    broken = find_broken_links()

    if broken:
        print(f"⚠ Found {len(broken)} broken wikilink(s):")
        print()

        # Group by source file
        by_file: dict[str, list[tuple[int, str, str]]] = {}
        for source_file, line_num, link_title, reason in broken:
            if source_file not in by_file:
                by_file[source_file] = []
            by_file[source_file].append((line_num, link_title, reason))

        for source_file in sorted(by_file.keys()):
            filepath = "wiki/" + source_file if source_file != "_index.md" else source_file
            print(f"  {filepath}:")
            for line_num, link_title, reason in sorted(by_file[source_file]):
                print(f"    Line {line_num}: [[{link_title}]] — {reason}")
    else:
        print("✓ No broken wikilinks found. All links resolve to existing pages.")

    print()

    if broken:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()

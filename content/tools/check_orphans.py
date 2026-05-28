#!/usr/bin/env python3
"""Find wiki pages that are not linked from any other page or from _index.md.

Orphan pages violate the wiki principle that every page must be reachable
from at least one other page and from _index.md.

Uses frontmatter 'title' fields for accurate title-to-filename resolution
(APA-style filenames, e.g. "Prompt Injection.md" ↔ [[Prompt Injection]]).
"""

import os
import re
import sys
from pathlib import Path

# Wiki root directory
WIKI_ROOT = Path(__file__).parent.parent
WIKI_DIR = WIKI_ROOT / "wiki"
INDEX_FILE = WIKI_ROOT / "_index.md"

REQUIRED_LINKS_FROM = {"_index.md"}  # Pages that MUST link to others


def extract_frontmatter_title(filepath: Path) -> str | None:
    """Extract the 'title' field from YAML frontmatter."""
    content = filepath.read_text(encoding="utf-8")
    # Match --- ... --- block
    fm = re.search(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if not fm:
        return None
    # Look for title: "..." or title: ...
    title_match = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', fm.group(1))
    if title_match:
        return title_match.group(1).strip()
    return None


def get_all_wiki_pages() -> dict[str, str]:
    """Get all wiki pages as {filename: canonical_title} mapping."""
    if not WIKI_DIR.exists():
        print(f"Error: wiki/ directory not found at {WIKI_DIR}")
        sys.exit(1)

    pages: dict[str, str] = {}
    for p in WIKI_DIR.iterdir():
        if p.is_file() and p.suffix == ".md":
            title = extract_frontmatter_title(p)
            # Fall back to filename-derived title if no frontmatter
            if not title:
                title = p.stem  # e.g. "Prompt Injection"
            pages[p.name] = title
    return pages


def extract_wikilinks_from_file(filepath: Path) -> set[str]:
    """Extract all [[wikilink]] references from a file."""
    content = filepath.read_text(encoding="utf-8")
    # Match [[Page Title]] pattern
    links = re.findall(r"\[\[(.+?)\]\]", content)
    return {link.strip() for link in links}


def find_orphans(pages: dict[str, str]) -> tuple[list[str], dict[str, list[str]]]:
    """Find pages that are not linked from any other page.

    Uses frontmatter 'title' fields for accurate resolution:
      [[Prompt Injection]] → Prompt Injection.md (via frontmatter title)

    Returns:
        Tuple of (orphan filenames, dict of pages with their incoming links)
    """
    # Build reverse lookup: canonical_title → filename
    title_to_file: dict[str, str] = {}
    for filename, title in pages.items():
        # Store case-sensitive and case-insensitive versions
        title_to_file[title] = filename
        title_to_file[title.lower()] = filename

    # Collect all wikilinks from all sources
    all_links: set[str] = set()

    # Check _index.md
    if INDEX_FILE.exists():
        all_links.update(extract_wikilinks_from_file(INDEX_FILE))

    # Check all wiki pages
    for page in WIKI_DIR.iterdir():
        if page.is_file() and page.suffix == ".md":
            all_links.update(extract_wikilinks_from_file(page))

    # Resolve wikilinks to filenames
    linked_files: set[str] = set()
    for link_title in all_links:
        # Exact match first
        if link_title in title_to_file:
            linked_files.add(title_to_file[link_title])
        # Case-insensitive match
        elif link_title.lower() in title_to_file:
            linked_files.add(title_to_file[link_title.lower()])

    # Build source mapping: which pages link to which
    page_link_sources: dict[str, list[str]] = {page: [] for page in pages}

    # Check _index.md
    if INDEX_FILE.exists():
        index_links = extract_wikilinks_from_file(INDEX_FILE)
        for link_title in index_links:
            if link_title in title_to_file:
                page_link_sources[title_to_file[link_title]].append("_index.md")
            elif link_title.lower() in title_to_file:
                page_link_sources[title_to_file[link_title.lower()]].append("_index.md")

    # Check all wiki pages for links
    for page in WIKI_DIR.iterdir():
        if page.is_file() and page.suffix == ".md":
            links = extract_wikilinks_from_file(page)
            for link_title in links:
                if link_title in title_to_file:
                    target = title_to_file[link_title]
                    if target in page_link_sources:
                        page_link_sources[target].append(page.name)
                elif link_title.lower() in title_to_file:
                    target = title_to_file[link_title.lower()]
                    if target in page_link_sources:
                        page_link_sources[target].append(page.name)

    # Find orphans (pages with no incoming links)
    orphans = [page for page, sources in page_link_sources.items() if not sources]

    return orphans, page_link_sources


def main():
    print("Checking for orphan pages...")
    print(f"Wiki directory: {WIKI_DIR}")
    print()

    pages = get_all_wiki_pages()
    print(f"Total wiki pages: {len(pages)}")
    print()

    orphans, link_sources = find_orphans(pages)

    if orphans:
        print(f"⚠ Found {len(orphans)} orphan page(s) not linked from any other page:")
        print()
        for orphan in sorted(orphans):
            print(f"  - wiki/{orphan}")

        print()
        print("Pages linked from multiple sources (good):")
        well_linked = {k: v for k, v in link_sources.items() if len(v) >= 2}
        for page, sources in sorted(well_linked.items()):
            print(f"  - wiki/{page} (linked from: {', '.join(sources)})")
    else:
        print("✓ No orphan pages found. All pages are linked from at least one other page.")

    print()

    # Summary of link sources — count pages linked from _index.md
    pages_in_index = sum(
        1 for page, sources in link_sources.items()
        if "_index.md" in sources
    )
    print(f"Pages in _index.md: {pages_in_index}/{len(pages)}")

    if orphans:
        sys.exit(1)  # Non-zero exit code if orphans found
    sys.exit(0)


if __name__ == "__main__":
    main()

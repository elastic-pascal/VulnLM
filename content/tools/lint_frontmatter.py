#!/usr/bin/env python3
"""Verify all wiki pages have required YAML frontmatter fields.

Checks for: title, tags, created, updated, sources
Reports missing fields and formatting issues.
"""

import os
import sys
from pathlib import Path
from datetime import datetime

try:
    import yaml
except ImportError:
    print("Error: PyYAML not installed. Install with: pip install pyyaml")
    sys.exit(1)

# Wiki root directory
WIKI_ROOT = Path(__file__).parent.parent
WIKI_DIR = WIKI_ROOT / "wiki"

REQUIRED_FIELDS = ["title", "tags", "created", "updated", "sources"]
OPTIONAL_FIELDS = ["tags", "mitre-atlas", "owasp-llm"]


def extract_frontmatter(filepath: Path) -> tuple[dict, str]:
    """Extract YAML frontmatter from a markdown file.

    Returns:
        Tuple of (parsed frontmatter dict, remaining content)
    """
    content = filepath.read_text(encoding="utf-8")

    # Check for frontmatter delimiter
    if not content.startswith("---"):
        return {}, content

    # Find end of frontmatter
    end_idx = content.index("---", 3)
    frontmatter_str = content[3:end_idx]
    remaining_content = content[end_idx + 3:]

    try:
        frontmatter = yaml.safe_load(frontmatter_str)
        if frontmatter is None:
            return {}, remaining_content
        return dict(frontmatter), remaining_content
    except yaml.YAMLError as e:
        print(f"  ⚠ YAML parsing error in {filepath.name}: {e}")
        return {}, content


def validate_date(date_str: str) -> bool:
    """Check if date string is in YYYY-MM-DD format."""
    try:
        datetime.strptime(str(date_str), "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


def check_frontmatter(page_path: Path) -> list[str]:
    """Check a single page for frontmatter issues.

    Returns:
        List of issues found (empty if none)
    """
    issues = []
    frontmatter, _ = extract_frontmatter(page_path)

    if not frontmatter:
        issues.append("Missing frontmatter entirely")
        return issues

    # Check required fields
    for field in REQUIRED_FIELDS:
        if field not in frontmatter:
            issues.append(f"Missing required field: '{field}'")

    # Validate field formats
    if "created" in frontmatter:
        if not validate_date(frontmatter["created"]):
            issues.append(f"Invalid date format for 'created': '{frontmatter['created']}' (expected YYYY-MM-DD)")

    if "updated" in frontmatter:
        if not validate_date(frontmatter["updated"]):
            issues.append(f"Invalid date format for 'updated': '{frontmatter['updated']}' (expected YYYY-MM-DD)")

    if "tags" in frontmatter:
        if not isinstance(frontmatter["tags"], list):
            issues.append("'tags' should be a list")
        elif len(frontmatter["tags"]) == 0:
            issues.append("'tags' is empty - consider adding at least one tag")

    if "sources" in frontmatter:
        if not isinstance(frontmatter["sources"], list):
            issues.append("'sources' should be a list")
        elif len(frontmatter["sources"]) == 0:
            issues.append("'sources' is empty - no source files referenced")

    return issues


def main():
    print("Linting wiki frontmatter...")
    print(f"Wiki directory: {WIKI_DIR}")
    print()

    if not WIKI_DIR.exists():
        print(f"Error: wiki/ directory not found at {WIKI_DIR}")
        sys.exit(1)

    pages = list(WIKI_DIR.glob("*.md"))
    if not pages:
        print("No wiki pages found.")
        sys.exit(0)

    print(f"Total wiki pages: {len(pages)}")
    print()

    # Track issues
    pages_with_issues: dict[str, list[str]] = {}
    all_issues: list[tuple[str, str]] = []  # (filename, issue)

    for page in sorted(pages):
        issues = check_frontmatter(page)
        if issues:
            pages_with_issues[page.name] = issues
            all_issues.extend((page.name, issue) for issue in issues)

    # Report results
    if pages_with_issues:
        print(f"⚠ Found {len(pages_with_issues)} page(s) with frontmatter issues:")
        print()

        for page_name, issues in sorted(pages_with_issues.items()):
            print(f"  wiki/{page_name}:")
            for issue in issues:
                print(f"    - {issue}")
    else:
        print("✓ All pages have valid frontmatter with required fields.")

    print()
    print(f"Summary: {len(all_issues)} issue(s) across {len(pages_with_issues)} page(s)")

    if pages_with_issues:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()

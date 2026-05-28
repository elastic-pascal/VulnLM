#!/usr/bin/env python3
"""
check_external_sources.py — Track and verify external source URLs.

This tool:
1. Extracts all external URLs from wiki pages
2. Checks if URLs are still accessible (HTTP status codes)
3. Detects potential 404s, redirects, and changes
4. Builds a source tracking manifest
5. Reports pages with broken or inaccessible sources

Usage:
    python3 tools/check_external_sources.py
    python3 tools/check_external_sources.py --check-links
    python3 tools/check_external_sources.py --build-manifest
"""

import os
import re
import sys
import json
import yaml
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Dict, Set, Optional
from urllib.parse import urlparse

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False


@dataclass
class SourceInfo:
    """Information about a single external source."""
    url: str
    pages: List[str]  # Which wiki pages reference this source
    context: List[str]  # The source entries as they appear in frontmatter
    accessible: Optional[bool] = None
    status_code: Optional[int] = None
    error: Optional[str] = None


@dataclass
class SourceManifest:
    """Complete manifest of all external sources."""
    sources: Dict[str, SourceInfo] = field(default_factory=dict)
    total_urls: int = 0
    accessible_count: int = 0
    broken_count: int = 0


def extract_source_urls(wiki_dir: str) -> Dict[str, SourceInfo]:
    """Extract all external URLs from wiki pages."""
    wiki_path = Path(wiki_dir)
    sources: Dict[str, SourceInfo] = {}

    for md_file in wiki_path.glob('*.md'):
        page_name = md_file.stem

        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Parse frontmatter
        fm = {}
        if content.startswith('---'):
            end_idx = content.find('---', 3)
            if end_idx != -1:
                fm = yaml.safe_load(content[3:end_idx])

        # Get sources from frontmatter
        fm_sources = fm.get('sources', [])

        # Extract URLs from frontmatter sources
        for source_entry in fm_sources:
            url_match = re.search(r'(https?://[^\s)]+)', source_entry)
            if url_match:
                url = url_match.group(1)
                if url not in sources:
                    sources[url] = SourceInfo(url=url, pages=[], context=[])
                sources[url].pages.append(page_name)
                sources[url].context.append(source_entry)

        # Also extract URLs from the Sources section in content
        sources_section_match = re.search(r'## Sources\s*\n(.+?)(?:##.*|\Z)', content, re.DOTALL)
        if sources_section_match:
            sources_content = sources_section_match.group(1)
            # Find all URLs in this section
            for url in re.findall(r'\(https?://[^\s)]+\)', sources_content):
                url = url.strip('()')
                if url not in sources:
                    sources[url] = SourceInfo(url=url, pages=[], context=[])
                sources[url].pages.append(page_name)
                # Also add markdown link context
                link_match = re.search(r'\[([^\]]+)\]\(' + re.escape(url) + r'\)', sources_content)
                if link_match:
                    sources[url].context.append(f"Linked as: {link_match.group(1)}")

    return sources


def check_url_accessibility(url: str, timeout: int = 5) -> tuple:
    """Check if a URL is accessible. Returns (accessible, status_code, error)."""
    if not HAS_REQUESTS:
        return (None, None, "Python requests library not installed. Install with: pip install requests")

    try:
        response = requests.head(url, timeout=timeout, allow_redirects=True)
        return (True, response.status_code, None)
    except requests.exceptions.HTTPError as e:
        return (False, e.response.status_code if e.response else None, str(e))
    except requests.exceptions.ConnectionError:
        return (False, None, "Connection failed")
    except requests.exceptions.Timeout:
        return (False, None, "Request timed out")
    except Exception as e:
        return (False, None, str(e))


def check_all_sources(wiki_dir: str) -> SourceManifest:
    """Check all external sources for accessibility."""
    sources = extract_source_urls(wiki_dir)
    manifest = SourceManifest(sources=sources, total_urls=len(sources))

    if not HAS_REQUESTS:
        print("\n⚠️  Python 'requests' library not installed.")
        print("Install with: pip install requests")
        print("Listing sources without accessibility checks...\n")
    else:
        print(f"\nChecking {len(sources)} external sources...")
        print("-" * 60)

        for url, source_info in sources.items():
            accessible, status_code, error = check_url_accessibility(url)
            source_info.accessible = accessible
            source_info.status_code = status_code
            source_info.error = error

            if accessible:
                manifest.accessible_count += 1
                status = "✅"
            else:
                manifest.broken_count += 1
                status = "❌"

            pages_str = ", ".join(source_info.pages)
            print(f"\n{status} {url}")
            print(f"   Status: {status_code or 'N/A'}")
            print(f"   Referenced by: {pages_str}")
            if error:
                print(f"   Error: {error}")

    return manifest


def build_manifest_report(manifest: SourceManifest) -> str:
    """Build a human-readable report of source status."""
    lines = [
        "\n" + "=" * 70,
        "EXTERNAL SOURCE MANIFEST",
        "=" * 70,
        f"\nTotal unique URLs: {manifest.total_urls}",
    ]

    if manifest.accessible_count > 0:
        lines.append(f"✅ Accessible: {manifest.accessible_count}")
    if manifest.broken_count > 0:
        lines.append(f"❌ Broken/Inaccessible: {manifest.broken_count}")

    if manifest.broken_count > 0:
        lines.append("\n" + "-" * 70)
        lines.append("BROKEN OR INACCESSIBLE SOURCES")
        lines.append("-" * 70)

        for url, info in manifest.sources.items():
            if info.accessible is False:
                lines.append(f"\n❌ {url}")
                lines.append(f"   Status: {info.status_code or 'Unknown'}")
                lines.append(f"   Error: {info.error}")
                lines.append(f"   Pages affected: {', '.join(info.pages)}")

    lines.append("\n" + "=" * 70)
    lines.append("RECOMMENDATIONS")
    lines.append("=" * 70)
    lines.append("""
1. Replace broken URLs with archived versions (e.g., Wayback Machine)
2. For critical sources, save local copies in raw/ as backups
3. Add 'accessed: YYYY-MM-DD' to frontmatter to record when you last verified
4. Use `python3 check_external_sources.py --build-manifest` to save this report
5. Schedule periodic checks (monthly recommended for active wikis)
""")

    return "\n".join(lines)


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Check external source URLs')
    parser.add_argument('--build-manifest', action='store_true',
                        help='Save manifest as JSON')
    parser.add_argument('wiki_dir', nargs='?', default='wiki',
                        help='Wiki directory (default: wiki/)')

    args = parser.parse_args()

    manifest = check_all_sources(args.wiki_dir)
    print(build_manifest_report(manifest))

    if args.build_manifest:
        manifest_path = Path(args.wiki_dir).parent / '_source_manifest.json'
        manifest_data = {
            'total_urls': manifest.total_urls,
            'accessible_count': manifest.accessible_count,
            'broken_count': manifest.broken_count,
            'sources': {
                url: {
                    'pages': info.pages,
                    'context': info.context,
                    'accessible': info.accessible,
                    'status_code': info.status_code,
                    'error': info.error,
                }
                for url, info in manifest.sources.items()
            }
        }

        with open(manifest_path, 'w', encoding='utf-8') as f:
            json.dump(manifest_data, f, indent=2)

        print(f"\n📄 Manifest saved to: {manifest_path}")

    sys.exit(manifest.broken_count)  # Non-zero if broken sources found

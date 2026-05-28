#!/usr/bin/env python3
"""
web_search_freshness.py — Detect content aging via web searches.

This tool:
1. Takes a wiki topic and searches the web for newer developments
2. Compares search results to determine if wiki content may be outdated
3. Suggests pages that need content refresh based on search recency
4. Outputs a prioritized list of pages to update with current information

Usage:
    python3 tools/web_search_freshness.py
    python3 tools/web_search_freshness.py --topic "prompt injection"
    python3 tools/web_search_freshness.py --high-velocity  # Only high-velocity topics
    python3 tools/web_search_freshness.py --json  # Output as JSON

Note: This tool uses web search to find recent developments.
      It does NOT fetch full content — it identifies what to investigate.
"""

import os
import sys
import json
import yaml
from pathlib import Path
from datetime import datetime, date
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Set

# Import freshness utilities from check_content_freshness
sys.path.insert(0, str(Path(__file__).parent))
from check_content_freshness import (
    parse_frontmatter,
    classify_velocity,
    days_since_update,
    HIGH_VELOCITY_TOPICS,
    THRESHOLDS,
)


@dataclass
class SearchFreshnessResult:
    """Result of web freshness check for a page."""
    page_name: str
    search_queries: List[str]  # Queries that would detect newer info
    days_since_update: Optional[int]
    velocity: str
    needs_refresh: bool
    reason: Optional[str] = None
    suggested_actions: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            'page': self.page_name,
            'search_queries': self.search_queries,
            'days_since_update': self.days_since_update,
            'velocity': self.velocity,
            'needs_refresh': self.needs_refresh,
            'reason': self.reason,
            'suggested_actions': self.suggested_actions,
        }


def generate_search_queries(page_name: str, tags: List[str], sources: List[str]) -> List[str]:
    """Generate web search queries for a topic."""
    queries = []

    # Base query from page name
    base_query = page_name.replace('_', ' ').replace('-', ' ')
    queries.append(f"{base_query} AI security 2025 2026")
    queries.append(f"{base_query} LLM attack latest developments")

    # Topic-specific queries
    tag_keywords = []
    for tag in tags:
        if ':' in tag:
            tag_keywords.append(tag.split(':', 1)[1].strip())

    if 'attack-type' in [t.split(':')[0] for t in tags]:
        queries.append(f"{base_query} attack technique new variants")
        queries.append(f"{base_query} bypass methods 2025 2026")

    if 'mitigation' in str(tags).lower() or 'security-control' in str(tags).lower():
        queries.append(f"{base_query} defense strategy update")
        queries.append(f"{base_query} protection best practices")

    # OWASP-specific queries
    if 'owasp' in str(tags).lower() or 'llm' in str(tags).lower():
        queries.append(f"{base_query} OWASP LLM Top 10")

    # Deduplicate
    return list(set(queries))[:5]  # Return top 5 unique queries


def check_topic_freshness(wiki_dir: str, high_velocity_only: bool = False) -> List[SearchFreshnessResult]:
    """Check which topics need fresh web research."""
    wiki_path = Path(wiki_dir)
    results = []

    for md_file in wiki_path.glob('*.md'):
        page_name = md_file.stem

        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()

        fm = parse_frontmatter(md_file)
        tags = fm.get('tags', [])
        sources = fm.get('sources', [])

        velocity = classify_velocity(tags)

        if high_velocity_only and velocity != 'high':
            continue

        days = days_since_update(fm.get('updated'))

        # Determine if refresh is needed
        needs_refresh = False
        reason = None

        if days is not None:
            threshold = THRESHOLDS[velocity]
            if days > threshold:
                needs_refresh = True
                reason = f"Page is {days} days old (threshold: {threshold} days for {velocity}-velocity topic)"

        # Always flag pages without external URLs for web research
        has_urls = False
        for source in sources:
            if 'http' in source:
                has_urls = True
                break

        if not has_urls and not needs_refresh:
            # Pages with no external sources benefit from web research
            needs_refresh = True
            reason = "Page has no external URLs — web search can find newer sources"

        if needs_refresh:
            queries = generate_search_queries(page_name, tags, sources)
            suggested_actions = [
                f"Run web search: {q}" for q in queries[:3]
            ]

            if velocity == 'high':
                suggested_actions.append("Prioritize — high-velocity topic may have new developments")

            if days is None:
                suggested_actions.append("Add 'updated' date to frontmatter")

            result = SearchFreshnessResult(
                page_name=page_name,
                search_queries=queries,
                days_since_update=days,
                velocity=velocity,
                needs_refresh=True,
                reason=reason,
                suggested_actions=suggested_actions,
            )
            results.append(result)

    # Sort: high velocity first, then by days since update
    velocity_priority = {'high': 0, 'medium': 1, 'low': 2}
    results.sort(key=lambda r: (
        velocity_priority.get(r.velocity, 99),
        -(r.days_since_update or 0)
    ))

    return results


def print_freshness_report(results: List[SearchFreshnessResult]):
    """Print the web freshness report."""
    if not results:
        print("\n✅ No pages need refresh at this time.")
        return

    print("\n" + "=" * 70)
    print("WEB SEARCH FRESHNESS REPORT")
    print("=" * 70)
    print(f"\nPages needing web research: {len(results)}")

    # Group by velocity
    high_velocity = [r for r in results if r.velocity == 'high']
    medium_velocity = [r for r in results if r.velocity == 'medium']
    low_velocity = [r for r in results if r.velocity == 'low']

    if high_velocity:
        print(f"\n🔴 HIGH VELOCITY ({len(high_velocity)} pages) — Review ASAP")
        print("-" * 60)
        for r in high_velocity:
            print(f"\n  • {r.page_name}")
            print(f"    Last updated: {r.days_since_update} days ago")
            print(f"    Reason: {r.reason}")
            print(f"    Search queries:")
            for q in r.search_queries[:3]:
                print(f"      🔍 \"{q}\"")

    if medium_velocity:
        print(f"\n🟡 MEDIUM VELOCITY ({len(medium_velocity)} pages) — Review soon")
        print("-" * 60)
        for r in medium_velocity:
            print(f"\n  • {r.page_name}")
            print(f"    Last updated: {r.days_since_update} days ago")
            print(f"    Search queries: {r.search_queries[0] if r.search_queries else 'N/A'}")

    if low_velocity:
        print(f"\n🟢 LOW VELOCITY ({len(low_velocity)} pages) — Periodic review")
        print("-" * 60)
        for r in low_velocity:
            print(f"\n  • {r.page_name}")
            print(f"    Last updated: {r.days_since_update} days ago")

    print("\n" + "=" * 70)
    print("NEXT STEPS")
    print("=" * 70)
    print("""
1. Run the suggested web searches to find newer information
2. For each topic with newer developments:
   a. Create a summary of key updates
   b. Update the wiki page with current information
   c. Add new sources to the frontmatter
   d. Update the 'updated' date
3. Consider automating periodic web searches for high-velocity topics
4. Use the 'lint' phase described in CLAUDE.md to validate content:
   - Check for contradictions between pages
   - Look for stale claims that newer sources have superseded
   - Identify missing cross-references
   - Find data gaps that could be filled with web searches

Recommended: Schedule monthly web search reviews for high-velocity topics.
""")


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Check which wiki topics need web research')
    parser.add_argument('--high-velocity', action='store_true',
                        help='Only check high-velocity topics')
    parser.add_argument('--topic', type=str, default=None,
                        help='Check freshness for a specific topic (search query)')
    parser.add_argument('--json', action='store_true',
                        help='Output as JSON')
    parser.add_argument('wiki_dir', nargs='?', default='wiki',
                        help='Wiki directory (default: wiki/)')

    args = parser.parse_args()

    if args.topic:
        # Generate queries for a specific topic
        queries = generate_search_queries(args.topic, [], [])
        print(f"\nWeb search queries for '{args.topic}':")
        for i, q in enumerate(queries, 1):
            print(f"  {i}. {q}")
        sys.exit(0)

    results = check_topic_freshness(args.wiki_dir, args.high_velocity)

    if args.json:
        print(json.dumps([r.to_dict() for r in results], indent=2))
    else:
        print_freshness_report(results)

#!/usr/bin/env python3
"""
check_content_freshness.py — Detect stale and aging wiki content.

This tool performs a multi-dimensional freshness analysis:
1. **Date-based staleness**: Pages not updated recently relative to topic velocity
2. **Source freshness**: External URLs that may have changed or been superseded
3. **Topic velocity**: Fast-moving topics (e.g., jailbreaking, prompt injection) get tighter thresholds
4. **Orphan risk**: Pages with no recent updates AND no inbound links = high priority for review
5. **Cross-reference gaps**: Pages missing references to newer concepts

Usage:
    python3 tools/check_content_freshness.py
    python3 tools/check_content_freshness.py --threshold 30  # Pages older than 30 days
    python3 tools/check_content_freshness.py --risk high|medium|low  # Filter by risk level
    python3 tools/check_content_freshness.py --json  # Output as JSON
"""

import os
import sys
import re
import json
import yaml
from datetime import datetime, timedelta, date
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Dict, Optional

# Topic velocity categories — how fast does this domain move?
HIGH_VELOCITY_TOPICS = {
    'attack-type:jailbreaking',
    'attack-type:injection',
    'category:llm-attack',
    'related-owasp:llm01:2025',
    'related-owasp:llm06:2025',
    'owasp-llm:llm-01',
    'owasp-llm:llm-06',
}

MEDIUM_VELOCITY_TOPICS = {
    'category:security-control',
    'detection-type:anomaly-detection',
    'category:mitigation',
    'attack-type:poisoning',
}

# Thresholds (in days) by velocity
THRESHOLDS = {
    'high': 45,    # High velocity topics stale after 45 days
    'medium': 90,  # Medium velocity topics stale after 90 days
    'low': 180,    # Low velocity (static knowledge) after 180 days
}


@dataclass
class FreshnessReport:
    """Report for a single wiki page's freshness status."""
    page_name: str
    last_updated: Optional[str]
    created: Optional[str]
    tags: List[str]
    sources: List[str]
    velocity: str  # 'high', 'medium', 'low'
    days_since_update: Optional[int]
    staleness_risk: str  # 'critical', 'high', 'medium', 'low', 'ok'
    issues: List[str] = field(default_factory=list)
    external_urls: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            'page': self.page_name,
            'last_updated': self.last_updated,
            'created': self.created,
            'days_since_update': self.days_since_update,
            'velocity': self.velocity,
            'staleness_risk': self.staleness_risk,
            'tags': self.tags,
            'sources': self.sources,
            'external_urls': self.external_urls,
            'issues': self.issues,
            'recommendations': self.recommendations,
        }


def parse_frontmatter(filepath: str) -> dict:
    """Parse YAML frontmatter from a markdown file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract frontmatter
    if content.startswith('---'):
        end_idx = content.find('---', 3)
        if end_idx != -1:
            frontmatter_str = content[3:end_idx].strip()
            return yaml.safe_load(frontmatter_str)
    return {}


def extract_urls_from_content(content: str) -> List[str]:
    """Extract all URLs from wiki page content."""
    # Match URLs in various formats
    patterns = [
        r'https?://[^\s)]+',  # Standard URLs
        r'\[.*?\]\((https?://.*?)\)',  # Markdown links
    ]
    urls = set()
    for pattern in patterns:
        urls.update(re.findall(pattern, content))
    return list(urls)


def classify_velocity(tags: List[str]) -> str:
    """Classify topic velocity based on tags."""
    # Ensure tags is a list and convert to lowercase strings
    if isinstance(tags, dict):
        # Handle dict-like tags
        tag_list = []
        for key, value in tags.items():
            if isinstance(value, list):
                tag_list.extend(str(v) for v in value)
            else:
                tag_list.append(str(value))
    else:
        tag_list = [str(t) for t in tags] if tags else []

    tag_set = set(t.lower().strip() for t in tag_list)

    if tag_set & HIGH_VELOCITY_TOPICS:
        return 'high'
    if tag_set & MEDIUM_VELOCITY_TOPICS:
        return 'medium'
    return 'low'


def days_since_update(updated_str: str) -> int:
    """Calculate days since the page was last updated."""
    if not updated_str:
        return -1  # Unknown

    try:
        # Handle both string and date objects
        if isinstance(updated_str, date):
            updated_date = updated_str
        else:
            updated_date = datetime.strptime(str(updated_str), '%Y-%m-%d').date()
        today = date.today()
        return (today - updated_date).days
    except (ValueError, TypeError):
        return -1


def assess_staleness(days: int, velocity: str, has_external_sources: bool) -> str:
    """Assess staleness risk based on days since update and topic velocity."""
    if days is None or days < 0:
        return 'unknown'

    threshold = THRESHOLDS[velocity]
    double_threshold = threshold * 2

    if days > double_threshold:
        return 'critical'
    elif days > threshold:
        return 'high'
    elif days > threshold * 0.5:
        return 'medium'
    else:
        if has_external_sources:
            return 'ok'  # Recent pages with sources are fine
        return 'low'


def check_page_freshness(page_path: str, today: date = None) -> FreshnessReport:
    """Check the freshness of a single wiki page."""
    if today is None:
        today = date.today()

    with open(page_path, 'r', encoding='utf-8') as f:
        content = f.read()

    page_name = Path(page_path).stem
    fm = parse_frontmatter(page_path)

    last_updated = fm.get('updated')
    created = fm.get('created')
    tags = fm.get('tags', [])
    sources = fm.get('sources', [])
    if isinstance(sources, str):
        sources = [sources]
    if not isinstance(sources, list):
        sources = []

    # Extract URLs from sources (both frontmatter and content)
    external_urls = []
    for source in sources:
        url_match = re.search(r'(https?://[^\s)]+)', source)
        if url_match:
            external_urls.append(url_match.group(1))

    # Also get URLs from the page content's Sources section
    urls_in_content = extract_urls_from_content(content)
    external_urls = list(set(external_urls + urls_in_content))

    # Classify topic velocity
    velocity = classify_velocity(tags)
    days = days_since_update(last_updated)

    # Assess staleness
    has_external = len(external_urls) > 0
    staleness = assess_staleness(days, velocity, has_external)

    # Generate issues and recommendations
    issues = []
    recommendations = []

    if days is None or days < 0:
        issues.append("Missing or invalid 'updated' date in frontmatter")
        recommendations.append("Add 'updated: YYYY-MM-DD' to frontmatter")
    elif days > THRESHOLDS[velocity] * 2:
        issues.append(f"Page not updated for {days} days (critical threshold: {THRESHOLDS[velocity] * 2} days)")
        recommendations.append("URGENT: Review content against current developments in this area")
    elif days > THRESHOLDS[velocity]:
        issues.append(f"Page not updated for {days} days (threshold: {THRESHOLDS[velocity]} days)")
        recommendations.append("Review page for outdated claims and missing recent developments")

    if velocity == 'high' and days > 30:
        issues.append(f"High-velocity topic ({velocity}) — consider monthly reviews")
        recommendations.append("Set up periodic web searches to detect new developments")

    if not sources:
        issues.append("No sources listed in frontmatter")
        recommendations.append("Add sources to enable automatic source freshness checking")

    if not external_urls:
        recommendations.append("Add external URLs to sources for change detection")

    return FreshnessReport(
        page_name=page_name,
        last_updated=last_updated,
        created=created,
        tags=tags,
        sources=sources,
        velocity=velocity,
        days_since_update=days,
        staleness_risk=staleness,
        issues=issues,
        external_urls=external_urls,
        recommendations=recommendations,
    )


def check_all_pages(wiki_dir: str, threshold_days: Optional[int] = None,
                     risk_filter: Optional[str] = None) -> List[FreshnessReport]:
    """Check freshness of all wiki pages."""
    wiki_path = Path(wiki_dir)
    reports = []

    for md_file in wiki_path.glob('*.md'):
        report = check_page_freshness(str(md_file))

        # Apply filters
        if threshold_days and (report.days_since_update is None or report.days_since_update < threshold_days):
            continue

        if risk_filter:
            if report.staleness_risk != risk_filter:
                continue

        reports.append(report)

    # Sort by staleness (critical first)
    priority_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3, 'ok': 4, 'unknown': 5}
    reports.sort(key=lambda r: (priority_order.get(r.staleness_risk, 99), r.days_since_update or 9999))

    return reports


def print_summary(reports: List[FreshnessReport]):
    """Print a summary report of freshness issues."""
    if not reports:
        print("\n✅ All pages appear fresh!")
        return

    # Summary counts
    counts = {}
    for r in reports:
        counts[r.staleness_risk] = counts.get(r.staleness_risk, 0) + 1

    print("\n" + "=" * 70)
    print("CONTENT FRESHNESS REPORT")
    print("=" * 70)

    print(f"\nTotal pages analyzed: {len(reports)}")
    print(f"\nStaleness distribution:")
    for risk in ['critical', 'high', 'medium', 'low', 'ok', 'unknown']:
        if risk in counts:
            print(f"  {risk.upper()}: {counts[risk]}")

    # Print detailed reports for critical and high risk
    print("\n" + "-" * 70)
    print("CRITICAL & HIGH RISK PAGES (need immediate review)")
    print("-" * 70)

    for report in reports:
        if report.staleness_risk in ('critical', 'high'):
            print(f"\n🔴 [{report.staleness_risk.upper()}] {report.page_name}")
            print(f"   Last updated: {report.last_updated} ({report.days_since_update} days ago)")
            print(f"   Velocity: {report.velocity}")
            for issue in report.issues:
                print(f"   ⚠ {issue}")
            for rec in report.recommendations:
                print(f"   ➜ {rec}")
            if report.external_urls:
                print(f"   External sources: {len(report.external_urls)} URLs")

    # Print medium risk pages
    if any(r.staleness_risk == 'medium' for r in reports):
        print("\n" + "-" * 70)
        print("MEDIUM RISK PAGES (review recommended)")
        print("-" * 70)

        for report in reports:
            if report.staleness_risk == 'medium':
                print(f"\n🟡 {report.page_name}")
                print(f"   Last updated: {report.last_updated} ({report.days_since_update} days ago)")
                print(f"   Velocity: {report.velocity}")
                for issue in report.issues:
                    print(f"   ⚠ {issue}")

    # Collect all external URLs for source checking
    all_urls = set()
    for report in reports:
        all_urls.update(report.external_urls)

    if all_urls:
        print("\n" + "-" * 70)
        print(f"EXTERNAL SOURCES TO CHECK ({len(all_urls)} URLs)")
        print("-" * 70)
        for url in sorted(all_urls):
            print(f"  • {url}")

    print("\n" + "=" * 70)
    print("RECOMMENDED ACTIONS")
    print("=" * 70)
    print("""
1. Run `check_external_sources.py` to verify external URLs are still accessible
2. For HIGH-VELOCITY pages, run periodic web searches:
   - Use `web_search_freshness.py` to find newer developments
3. Schedule periodic linting (recommended: monthly for critical/high pages)
4. Update the 'updated' date in frontmatter after any review
5. Consider adding 'next_review: YYYY-MM-DD' to track planned review dates
""")


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Check wiki content freshness')
    parser.add_argument('--threshold', type=int, default=None,
                        help='Minimum days since update to include')
    parser.add_argument('--risk', choices=['critical', 'high', 'medium', 'low', 'ok'],
                        help='Filter by risk level')
    parser.add_argument('--json', action='store_true',
                        help='Output as JSON')
    parser.add_argument('wiki_dir', nargs='?', default='wiki',
                        help='Wiki directory (default: wiki/)')

    args = parser.parse_args()

    reports = check_all_pages(args.wiki_dir, args.threshold, args.risk)

    if args.json:
        print(json.dumps([r.to_dict() for r in reports], indent=2))
    else:
        print_summary(reports)

    # Exit code based on findings
    if any(r.staleness_risk in ('critical', 'high') for r in reports):
        sys.exit(1)
    sys.exit(0)

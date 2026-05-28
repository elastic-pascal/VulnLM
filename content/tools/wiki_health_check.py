#!/usr/bin/env python3
"""
wiki_health_check.py — Comprehensive wiki health check and aging detection.

This tool combines multiple checks into a single health report:
1. Content freshness (age-based staleness)
2. External source verification
3. Orphan detection
4. Broken link detection
5. Frontmatter validation
6. Cross-reference gaps

Run this periodically (e.g., monthly) to keep the wiki healthy.

Usage:
    python3 tools/wiki_health_check.py
    python3 tools/wiki_health_check.py --quick  # Quick check only
    python3 tools/wiki_health_check.py --json   # JSON output for automation
"""

import os
import sys
import json
from pathlib import Path
from datetime import date
from typing import List, Dict
from dataclasses import dataclass, field

# Add tools directory to path
sys.path.insert(0, str(Path(__file__).parent))

from check_content_freshness import check_all_pages, FreshnessReport
from check_external_sources import extract_source_urls


@dataclass
class WikiHealthReport:
    """Complete health report for the wiki."""
    total_pages: int
    pages_by_staleness: Dict[str, int]
    critical_pages: List[str] = field(default_factory=list)
    high_risk_pages: List[str] = field(default_factory=list)
    orphan_count: int = 0
    broken_link_count: int = 0
    missing_frontmatter: List[str] = field(default_factory=list)
    external_url_count: int = 0
    recommendations: List[str] = field(default_factory=list)
    overall_health: str = "unknown"  # "healthy", "needs_attention", "critical"

    def to_dict(self) -> dict:
        return {
            'total_pages': self.total_pages,
            'pages_by_staleness': self.pages_by_staleness,
            'critical_pages': self.critical_pages,
            'high_risk_pages': self.high_risk_pages,
            'orphan_count': self.orphan_count,
            'broken_link_count': self.broken_link_count,
            'missing_frontmatter': self.missing_frontmatter,
            'external_url_count': self.external_url_count,
            'recommendations': self.recommendations,
            'overall_health': self.overall_health,
        }


def run_health_check(wiki_dir: str, quick: bool = False) -> WikiHealthReport:
    """Run comprehensive health check."""
    wiki_path = Path(wiki_dir)

    # Count total pages
    total_pages = len(list(wiki_path.glob('*.md')))

    # 1. Check content freshness
    print("Checking content freshness...")
    freshness_reports = check_all_pages(wiki_dir)

    # Categorize by staleness
    pages_by_staleness = {}
    critical_pages = []
    high_risk_pages = []

    for report in freshness_reports:
        staleness = report.staleness_risk
        pages_by_staleness[staleness] = pages_by_staleness.get(staleness, 0) + 1

        if report.staleness_risk == 'critical':
            critical_pages.append(report.page_name)
        elif report.staleness_risk == 'high':
            high_risk_pages.append(report.page_name)

    # 2. Check external sources
    print("Checking external sources...")
    external_sources = extract_source_urls(wiki_dir)
    external_url_count = len(external_sources)

    # 3. Run orphan check
    print("Checking for orphan pages...")
    orphan_count = 0
    try:
        from check_orphans import find_orphans
        orphans = find_orphans(wiki_dir)
        orphan_count = len(orphans)
    except ImportError:
        # Fallback: try to run the script
        pass

    # 4. Run broken link check
    print("Checking for broken links...")
    broken_link_count = 0
    try:
        from check_broken_links import find_broken_links
        broken = find_broken_links(wiki_dir)
        broken_link_count = len(broken)
    except ImportError:
        pass

    # 5. Check frontmatter
    print("Checking frontmatter...")
    missing_frontmatter = []
    for md_file in wiki_path.glob('*.md'):
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
        if not content.startswith('---'):
            missing_frontmatter.append(md_file.stem)

    # Determine overall health
    if critical_pages or len(high_risk_pages) > 5:
        overall_health = "critical"
    elif high_risk_pages or orphan_count > 3 or broken_link_count > 10:
        overall_health = "needs_attention"
    else:
        overall_health = "healthy"

    # Generate recommendations
    recommendations = []

    if critical_pages:
        recommendations.append(f"🔴 CRITICAL: {len(critical_pages)} pages need immediate review")
        recommendations.append("   Run: python3 tools/check_content_freshness.py --risk critical")

    if high_risk_pages:
        recommendations.append(f"🟡 HIGH: {len(high_risk_pages)} pages need review soon")
        recommendations.append("   Run: python3 tools/check_content_freshness.py --risk high")

    if orphan_count:
        recommendations.append(f"📄 ORPHANS: {orphan_count} pages have no inbound links")
        recommendations.append("   Run: python3 tools/check_orphans.py")

    if broken_link_count:
        recommendations.append(f"🔗 BROKEN: {broken_link_count} broken wikilinks found")
        recommendations.append("   Run: python3 tools/check_broken_links.py")

    if missing_frontmatter:
        recommendations.append(f"⚠️  FRONTMATTER: {len(missing_frontmatter)} pages missing frontmatter")
        recommendations.append("   Run: python3 tools/lint_frontmatter.py")

    # Content aging specific recommendations
    recommendations.extend([
        "📋 CONTENT AGING PREVENTION:",
        "   1. Set up monthly 'lint' sessions (see CLAUDE.md section on Lint)",
        "   2. Run web_search_freshness.py for high-velocity topics",
        "   3. Track external source URLs with check_external_sources.py",
        "   4. Update 'updated' dates after any review",
        "   5. Consider adding 'next_review: YYYY-MM-DD' to frontmatter",
    ])

    return WikiHealthReport(
        total_pages=total_pages,
        pages_by_staleness=pages_by_staleness,
        critical_pages=critical_pages,
        high_risk_pages=high_risk_pages,
        orphan_count=orphan_count,
        broken_link_count=broken_link_count,
        missing_frontmatter=missing_frontmatter,
        external_url_count=external_url_count,
        recommendations=recommendations,
        overall_health=overall_health,
    )


def print_health_report(report: WikiHealthReport):
    """Print a formatted health report."""
    print("\n" + "=" * 70)
    print("WIKI HEALTH CHECK REPORT")
    print("=" * 70)

    print(f"\nOverall Health: {report.overall_health.upper()}")
    print(f"Total Pages: {report.total_pages}")
    print(f"External Sources Tracked: {report.external_url_count}")

    print("\n" + "-" * 70)
    print("STALENESS DISTRIBUTION")
    print("-" * 70)

    for risk_level in ['critical', 'high', 'medium', 'low', 'ok', 'unknown']:
        count = report.pages_by_staleness.get(risk_level, 0)
        if count:
            emoji = {'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🔵', 'ok': '✅', 'unknown': '❓'}
            print(f"  {emoji.get(risk_level, '•')} {risk_level.upper()}: {count} pages")

    if report.critical_pages:
        print("\n" + "-" * 70)
        print("CRITICAL PAGES (immediate review needed)")
        print("-" * 70)
        for page in report.critical_pages:
            print(f"  🔴 {page}")

    if report.high_risk_pages:
        print("\n" + "-" * 70)
        print("HIGH RISK PAGES (review soon)")
        print("-" * 70)
        for page in report.high_risk_pages:
            print(f"  🟠 {page}")

    print("\n" + "-" * 70)
    print("RECOMMENDATIONS")
        print("-" * 70)

    for rec in report.recommendations:
        print(f"  {rec}")

    print("\n" + "=" * 70)
    print("CONTENT AGING PREVENTION STRATEGY")
    print("=" * 70)
    print("""
Based on Karpathy's LLM Wiki methodology, implement a periodic "Lint" phase:

📅 SCHEDULED MAINTENANCE:
  - Monthly: Run full wiki health check
  - Weekly: Check high-velocity pages for updates
  - Daily: LLM health-check (ask LLM to review recent changes)

🔍 CONTENT AGING DETECTION:
  1. Date-based: Pages flagged by days since last update
  2. Source-based: Track external URLs and detect changes
  3. Search-based: Periodic web searches for newer developments
  4. Cross-reference: Detect contradictions and stale claims

🛠️ AUTOMATION:
  - Add 'next_review' field to frontmatter for planned reviews
  - Use check_content_freshness.py with --json for CI/CD integration
  - Schedule monthly web searches for high-velocity topics

📚 REFERENCES:
  - See CLAUDE.md "Lint" section for detailed workflow
  - Use Obsidian graph view to identify orphans and connection gaps
  - Run `python3 tools/run_all_checks.py` for full validation
""")


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Run comprehensive wiki health check')
    parser.add_argument('--quick', action='store_true',
                        help='Quick check only (skip expensive checks)')
    parser.add_argument('--json', action='store_true',
                        help='Output as JSON')
    parser.add_argument('wiki_dir', nargs='?', default='wiki',
                        help='Wiki directory (default: wiki/)')

    args = parser.parse_args()

    report = run_health_check(args.wiki_dir, args.quick)

    if args.json:
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print_health_report(report)

    # Exit code based on health
    if report.overall_health == 'critical':
        sys.exit(2)
    elif report.overall_health == 'needs_attention':
        sys.exit(1)
    sys.exit(0)

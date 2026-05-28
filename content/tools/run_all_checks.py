#!/usr/bin/env python3
"""Run all wiki maintenance checks.

Aggregates results from all linting tools and provides a summary.
Includes both structural checks and content freshness checks.
"""

import subprocess
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).parent

# Structural checks (always run)
STRUCTURAL_CHECKS = [
    ("lint_frontmatter.py", "Frontmatter validation"),
    ("check_orphans.py", "Orphan page detection"),
    ("check_broken_links.py", "Broken link detection"),
]

# Content freshness checks (optional, can be disabled)
FRESHNESS_CHECKS = [
    ("check_content_freshness.py", "Content freshness analysis"),
    ("web_search_freshness.py", "Web research freshness"),
]

# Health check (comprehensive)
HEALTH_CHECKS = [
    ("wiki_health_check.py", "Comprehensive health check"),
]


def run_check(script: str, description: str) -> tuple[bool, str]:
    """Run a single check script and return (success, output)."""
    script_path = TOOLS_DIR / script
    if not script_path.exists():
        return False, f"Script not found: {script}"

    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            timeout=120,  # Increased timeout for freshness checks
        )
        # Check content freshness returns 1 if issues found, which is expected
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, f"Timeout after 120 seconds"
    except Exception as e:
        return False, f"Error running {script}: {e}"


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Run all wiki maintenance checks')
    parser.add_argument('--freshness', action='store_true',
                        help='Include content freshness checks')
    parser.add_argument('--health', action='store_true',
                        help='Run comprehensive health check')
    parser.add_argument('--quick', action='store_true',
                        help='Quick structural checks only')
    args = parser.parse_args()

    print("=" * 60)
    print("Wiki Maintenance — All Checks")
    print("=" * 60)
    print()

    results = {}
    issues_found = False

    # Always run structural checks
    for script, description in STRUCTURAL_CHECKS:
        print(f"Running: {description}...")
        success, output = run_check(script, description)
        results[script] = (success, output)

        if success:
            print(f"  ✓ {description} passed\n")
        else:
            issues_found = True
            print(f"  ✗ {description} found issues\n")
            print(output)
            print()

    # Run freshness checks if requested
    if args.freshness and not args.quick:
        print("\n" + "=" * 60)
        print("Content Freshness Checks")
        print("=" * 60)
        print()

        for script, description in FRESHNESS_CHECKS:
            print(f"Running: {description}...")
            success, output = run_check(script, description)
            results[script] = (success, output)

            # Freshness checks often report issues (expected), so note this
            print(f"  ⚠ {description} completed (issues are expected)\n")
            print(output)
            print()

    # Run health check if requested
    if args.health:
        print("\n" + "=" * 60)
        print("Comprehensive Health Check")
        print("=" * 60)
        print()

        for script, description in HEALTH_CHECKS:
            print(f"Running: {description}...")
            success, output = run_check(script, description)
            results[script] = (success, output)

            print(output)
            print()

    # Summary
    print("=" * 60)
    print("Summary")
    print("=" * 60)

    total = len(results)
    passed = sum(1 for success, _ in results.values() if success)
    failed = total - passed

    print(f"  Checks run: {total}")
    print(f"  Passed: {passed}")
    print(f"  Failed: {failed}")
    print()

    if failed > 0:
        print("Action needed:")
        for script, (success, output) in results.items():
            if not success:
                print(f"  - Review output from {script}")

    print()

    sys.exit(1 if issues_found else 0)


if __name__ == "__main__":
    main()

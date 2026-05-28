# Wiki Maintenance Tools

Python scripts to accelerate linting, maintenance, and **content aging detection** of this LLM wiki.

## Usage

```bash
# Run all structural checks
python3 tools/run_all_checks.py

# Run all checks including content freshness
python3 tools/run_all_checks.py --freshness

# Run comprehensive health check
python3 tools/run_all_checks.py --health

# Run individual checks
python3 tools/check_orphans.py
python3 tools/lint_frontmatter.py
python3 tools/check_broken_links.py
python3 tools/fix_broken_wikilinks.py
python3 tools/check_content_freshness.py
python3 tools/check_external_sources.py
python3 tools/web_search_freshness.py
python3 tools/wiki_health_check.py
```

---

## Structural Integrity Tools

### `check_orphans.py`
Find wiki pages that are not linked from any other page. Orphan pages violate the wiki principle that every page must be reachable from at least one other page and from `_index.md`.

### `lint_frontmatter.py`
Verify all wiki pages have required YAML frontmatter fields: `title`, `tags`, `created`, `updated`, and `sources`. Reports missing fields and formatting issues.

### `check_broken_links.py`
Find wikilinks (`[[Page Title]]`) that point to non-existent pages. Also finds links with inconsistent casing or naming.

### `fix_broken_wikilinks.py`
Auto-fix broken wikilinks by mapping them to canonical filenames. Uses a mapping of known broken link patterns to their correct filenames.

### `add_aliases_from_wikilinks.py`
Scans the entire vault for all `[[wikilinks]]` and automatically generates the `aliases` array in each file's frontmatter.

### `rename_to_apastyle.py`
Renames kebab-case files to APA-style; updates wikilinks across vault.

---

## Content Aging & Freshness Tools

### `check_content_freshness.py`
**Detect stale wiki content based on multiple dimensions:**

1. **Date-based staleness**: Pages not updated recently relative to topic velocity
2. **Topic velocity classification**: Fast-moving topics (jailbreaking, prompt injection) get tighter thresholds
3. **Cross-reference gaps**: Pages missing references to newer concepts

**Velocity Thresholds:**
| Category | Stale After | Description |
|----------|-------------|-------------|
| High | 45 days | Attack techniques, jailbreaking, prompt injection |
| Medium | 90 days | Security controls, mitigation strategies |
| Low | 180 days | Static concepts, foundational knowledge |

**Usage:**
```bash
# Full freshness report
python3 tools/check_content_freshness.py

# Pages older than 30 days
python3 tools/check_content_freshness.py --threshold 30

# Only critical risk pages
python3 tools/check_content_freshness.py --risk critical

# JSON output for CI/CD
python3 tools/check_content_freshness.py --json
```

### `check_external_sources.py`
**Track and verify external source URLs:**

- Extracts all external URLs from wiki pages
- Checks HTTP status codes (404, redirects, etc.)
- Builds a source tracking manifest
- Reports pages with broken or inaccessible sources

**Usage:**
```bash
# Check all external sources
python3 tools/check_external_sources.py

# Save manifest as JSON
python3 tools/check_external_sources.py --build-manifest
```

### `web_search_freshness.py`
**Detect content aging via web search queries:**

- Generates web search queries for each topic
- Identifies pages that need fresh web research
- Suggests search queries to find newer developments
- Prioritizes high-velocity topics

**Usage:**
```bash
# Full web freshness report
python3 tools/web_search_freshness.py

# Only high-velocity topics
python3 tools/web_search_freshness.py --high-velocity

# Queries for a specific topic
python3 tools/web_search_freshness.py --topic "prompt injection"
```

### `wiki_health_check.py`
**Comprehensive wiki health check combining all tools:**

- Content freshness analysis
- External source verification
- Orphan detection
- Broken link detection
- Frontmatter validation
- Cross-reference gaps

**Usage:**
```bash
# Full health check
python3 tools/wiki_health_check.py

# JSON output for automation
python3 tools/wiki_health_check.py --json
```

---

## Content Aging Prevention Strategy

Based on [Karpathy's LLM Wiki methodology](https://gist.github.com/karpathy/d15916c3a889e7819a0676798154e63a), implement a periodic **"Lint" phase**:

### 📅 Scheduled Maintenance

| Frequency | Action |
|-----------|--------|
| **Monthly** | Run full wiki health check (`wiki_health_check.py`) |
| **Weekly** | Check high-velocity pages for updates |
| **Daily** | LLM health-check (ask LLM to review recent changes) |

### 🔍 Content Aging Detection Methods

1. **Date-based**: Pages flagged by days since last update
2. **Source-based**: Track external URLs and detect changes
3. **Search-based**: Periodic web searches for newer developments
4. **Cross-reference**: Detect contradictions and stale claims

### 🛠️ Automation Recommendations

1. **Add `next_review` field to frontmatter** for planned review dates:
   ```yaml
   ---
   title: "Topic Name"
   created: 2025-04-15
   updated: 2025-04-15
   next_review: 2025-05-15  # Scheduled review date
   ---
   ```

2. **Use CI/CD integration** with `--json` output:
   ```bash
   python3 tools/check_content_freshness.py --json > freshness_report.json
   python3 tools/wiki_health_check.py --json > health_report.json
   ```

3. **Schedule monthly web searches** for high-velocity topics

### 📚 References

- See `CLAUDE.md` section 9 ("Lint") for detailed workflow
- Use Obsidian graph view to identify orphans and connection gaps
- Run `python3 tools/run_all_checks.py --freshness` for full validation

---

## Adding New Tools

When adding new tools:
1. Create a Python script in this directory
2. Include a `__main__` block so it can be run directly
3. Print clear, actionable output
4. Exit with code 0 on success, non-zero if issues found
5. Update this README with the new tool's documentation

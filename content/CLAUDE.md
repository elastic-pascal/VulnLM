# AI Security LLM Wiki — Schema (CLAUDE.md)

> This schema defines how to ingest sources, structure knowledge, and maintain this wiki.  
> **Co-evolve this file over time** as the domain and workflow mature.

---

## 1. Wiki Purpose

This wiki documents **AI security and LLM red teaming knowledge**. It serves as a consultative resource for:

- Understanding attack techniques and methodologies
- Discovering new ideas by connecting existing knowledge
- Maintaining an evolving taxonomy of threats, vulnerabilities, and mitigations
- Supporting red team exercises and security research

**You** are responsible for sourcing, exploration, and asking the right questions.  
**The LLM** handles summarizing, cross-referencing, filing, and bookkeeping.

---

## 2. Directory Structure

```
/home/user/ai-security/
├── CLAUDE.md          ← This file (the schema)
├── raw/               ← Incoming source documents (markdown, text, etc.)
│   └── *.md           ← Unprocessed source files
├── wiki/              ← Curated wiki pages (markdown notes)
│   ├── Prompt Injection.md
│   ├── Sensitive Information Disclosure (LLM02:2025).md
│   ├── LLM Supply Chain Overview.md
│   └── ...
├── tools/             ← Python scripts for linting and maintenance
│   ├── README.md                       ← Tool documentation
│   ├── run_all_checks.py               ← Run all checks
│   ├── check_orphans.py                ← Find orphan pages
│   ├── lint_frontmatter.py             ← Validate frontmatter
│   ├── check_broken_links.py           ← Find broken wikilinks
│   ├── fix_broken_wikilinks.py         ← Auto-fix broken wikilinks to canonical filenames
│   └── add_aliases_from_wikilinks.py   ← Auto-add aliases from wikilink usage
├── _index.md          ← Master index / table of contents
└── _taxonomy.md       ← Threat taxonomy (continuously maintained)
```

### Rules

- **`raw/`**: Drop unprocessed sources here. Never edit files in `raw/`.
- **`wiki/`**: LLM-generated knowledge pages. Each file is a self-contained note.
- **`_index.md`**: Auto-generated master index listing all wiki pages with brief descriptions. Update after every new page.
- **`_taxonomy.md`**: Hierarchical threat/attack taxonomy. Update whenever new attack categories or sub-categories emerge from ingested sources.

---

## 3. Source Ingestion Workflow

When new sources appear in `raw/`, follow this process:

### Step 1: Read and Analyze

- Read each source file in `raw/`
- Identify the **core topic(s)**, **attack types**, **techniques**, **examples**, and **mitigations**
- Note any relationships to existing wiki pages

### Step 2: Generate Granular Summaries

- **Do NOT write a single monolithic summary.** Break the source into focused topics.
- Each distinct concept gets its **own wiki page** in `wiki/`.
- Example: A source about "Prompt Injection" should produce pages for:
  - The main concept
  - Sub-types (e.g., direct injection, indirect injection)
  - Notable examples or case studies
  - Mitigation strategies

### Step 3: Create Wiki Pages

For each topic, create a markdown file in `wiki/` with:

**Naming convention**: APA-style (Title Case with spaces), matching the `title` field in frontmatter.  
Example: `wiki/Prompt Injection.md`, `wiki/Data Poisoning Targeted.md`

The filename **must match** the wikilink text exactly. `[[Prompt Injection]]` resolves to `Prompt Injection.md`.

**Required frontmatter** (YAML):

```yaml
---
title: "Topic Name"
tags:
  - category/<category>
  - attack-type/<type>
  - mitre-atlas/<MITRE mapping if applicable>
  - owasp-llm/<OWASP LLM Top 10 category if applicable>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
sources:
  - "raw/llm01-2025-prompt-injection.md"
aliases:
  - "Alternate Name 1"
  - "Alternate Name 2"
---
```

**Aliases** are mandatory for wikilink resolution and variant name coverage. Obsidian resolves `[[wikilinks]]` by matching the link text to either:
1. The file name (exact match, since filenames use APA-style)
2. The `title` field in frontmatter
3. Any entry in the `aliases` array

Since wiki pages now use APA-style filenames (e.g., `Rate Limiting for LLMs.md`), wikilinks like `[[Rate Limiting for LLMs]]` resolve directly. However, aliases should still be used for alternative naming conventions, abbreviations, or legacy references. Run `python3 tools/add_aliases_from_wikilinks.py --apply` periodically to auto-generate aliases from observed link usage.

**Page structure**:

```markdown
---
(frontmatter)
---

# Topic Name

## Overview
(Concise definition of the concept)

## Attack Mechanics
(How the attack works, step-by-step)

## Examples
(Known instances, case studies, or synthetic demonstrations)

## Variants
(Related techniques, sub-types)

## Mitigations
(Detection, prevention, and response strategies)

## Related
- [[Related Topic 1]]
- [[Related Topic 2]]

## Sources
- `raw/source-file.md`
```

### Step 4: Update Cross-References

- Every new wiki page **must link to related topics** using `[[wikilink]]` syntax.
- Every existing wiki page that references the new topic **must be updated** with links to it.
- Maintain bi-directional links where appropriate.

### Step 5: Update `_taxonomy.md`

- Add or update entries in the threat taxonomy to reflect newly ingested knowledge.
- Ensure every attack technique is categorized.
- Maintain hierarchical structure (category → sub-category → technique → variant).

### Step 6: Update `_index.md`

- Add all new pages to the master index with a one-line description.
- Keep the index sorted alphabetically within categories.

---

## 4. Naming Conventions

| Element | Convention | Example |
|---|---|---|
| Wiki pages | `wiki/<Page Title>.md` (APA-style) | `wiki/Prompt Injection.md` |
| Frontmatter tags | `category/<name>`, `attack-type/<type>` | `category/llm-attack`, `attack-type/injection` |
| Frontmatter aliases | Alternative names, abbreviations, legacy references | `aliases: ["Rate Limiting", "Rate Limiting for LLMs"]` |
| Wikilinks | `[[Page Title]]` (must match filename) | `[[Prompt Injection]]` |
| Source references | Relative path in quotes | `"raw/llm01-2025-prompt-injection.md"` |

---

## 5. Taxonomy Maintenance

`_taxonomy.md` must be a **living document** that categorizes all known threats. Structure:

```
# AI Security Threat Taxonomy

## 1. Prompt Engineering Attacks
- 1.1 Prompt Injection
  - 1.1.1 Direct Injection
  - 1.1.2 Indirect Injection
  - 1.1.3 Prompt Leaking
- 1.2 Prompt Overriding
- 1.3 Jailbreaking

## 2. Data Integrity Attacks
- 2.1 Data Poisoning
  - 2.1.1 Training Data Poisoning
  - 2.1.2 Fine-tuning Poisoning
- 2.2 Data Exfiltration
...
```

Update the taxonomy whenever:
- A new attack category emerges
- A sub-technique warrants its own entry
- A relationship between techniques becomes clear

---

## 6. Granular Summary Principles

- **One concept, one page.** If a topic has multiple facets, split them.
- **Cross-link aggressively.** Every page should link to at least 3 related pages.
- **No orphan pages.** Every wiki page must be linked from at least one other page and from `_index.md`.
- **Be specific.** Prefer `wiki/Data Poisoning Targeted.md` over dumping everything into `wiki/Data Poisoning.md`.
- **Frontmatter is mandatory.** Every page must have YAML frontmatter with tags, dates, and source references.

---

## 7. Response Guidelines for Consultation

When the user asks questions or seeks consultation:

- **Search the wiki first** for relevant pages before answering.
- **Reference specific pages** using wikilinks in your response: "See [[Prompt Injection]] for details on direct injection techniques."
- **Suggest related topics** that the user might find relevant.
- **If the answer isn't in the wiki**, state that clearly and offer to research or ingest additional sources.
- **Use Obsidian-style links** (`[[Page Title]]`) when referring to wiki content.

---

## 8. Quality Standards

- **Accuracy over completeness.** It's better to have fewer pages that are correct than many that are wrong.
- **Cite sources** in frontmatter, not in prose.
- **No speculation.** If a technique's effectiveness is unclear, note that explicitly.
- **Flag outdated info.** If a mitigation is no longer effective, note when it became obsolete.
- **Version awareness.** Track changes to attack techniques (e.g., "as of 2025 Q2...").

---

## 9. Tools and Integrations

### Structural Integrity Tools

| Script | Purpose | Usage |
|---|---|---|
| `lint_frontmatter.py` | Validates frontmatter structure | `python3 tools/lint_frontmatter.py` |
| `check_orphans.py` | Finds pages with zero inbound links | `python3 tools/check_orphans.py` |
| `check_broken_links.py` | Finds wikilinks that don't resolve to any file | `python3 tools/check_broken_links.py` |
| `fix_broken_wikilinks.py` | Auto-fixes broken wikilinks | `python3 tools/fix_broken_wikilinks.py [--apply]` |
| `add_aliases_from_wikilinks.py` | Adds missing aliases from wikilink usage | `python3 tools/add_aliases_from_wikilinks.py [--apply]` |
| `rename_to_apastyle.py` | Renames files to APA-style | `python3 tools/rename_to_apastyle.py [--apply]` |
| `run_all_checks.py` | Runs all structural checks | `python3 tools/run_all_checks.py` |

### Content Aging & Freshness Tools

| Script | Purpose | Usage |
|---|---|---|
| `check_content_freshness.py` | Detects stale content based on update age and topic velocity | `python3 tools/check_content_freshness.py` |
| `check_external_sources.py` | Verifies external source URLs are still accessible | `python3 tools/check_external_sources.py` |
| `web_search_freshness.py` | Generates web search queries to find newer developments | `python3 tools/web_search_freshness.py` |
| `wiki_health_check.py` | Comprehensive health check combining all tools | `python3 tools/wiki_health_check.py` |

### File Renaming Workflow

1. When renaming files, run `rename_to_apastyle.py` (dry-run by default) to preview changes
2. Review the mapping of old → new filenames
3. Apply changes with `--apply` flag
4. The tool automatically:
   - Renames files from kebab-case to APA-style (matching frontmatter `title`)
   - Updates wikilinks across the vault
   - Adds kebab-case names as aliases for backward compatibility
5. Commit with git: descriptive messages

### Alias Management Workflow

1. After adding or updating wikilinks, run `add_aliases_from_wikilinks.py` (dry-run by default)
2. Review the preview output to verify correctness
3. Apply changes with `--apply` flag
4. Commit with git: descriptive messages

### Broken Link Fixing Workflow

1. Run `check_broken_links.py` to find broken wikilinks
2. Run `fix_broken_wikilinks.py` (dry-run by default) to see what can be auto-fixed
3. Review the report — broken links are categorized as:
   - **Fixable**: Links that can be corrected by mapping to canonical filenames (e.g., `[[Unbounded Consumption]]` → `[[Unbounded Consumption (LLM10:2025)]]`)
   - **Missing pages**: Links to pages that don't exist yet (e.g., `[[Jailbreaking]]`)
4. Apply fixes with `--apply` flag
5. For **missing pages**, create the page or remove the link manually
6. Commit with git: descriptive messages

**Common fix patterns**:
- **Hyphen mismatches**: `[[Side Channel Attacks on LLMs]]` → `[[Side-Channel Attacks on LLMs]]`
- **Short → Full form**: `[[Excessive Agency]]` → `[[Excessive Agency (LLM06:2025)]]`
- **Ampersand vs. "and"**: `[[Data & Model Poisoning]]` → `[[Data and Model Poisoning Overview]]`
- **Vendor names**: `[[NVIDIA NeMo Guardrails]]` → `[[Vendor NeMo Guardrails]]`

### Optional Integrations

- **Obsidian graph view**: Review connections and identify orphan pages regularly.
- **Dataview plugin**: Use frontmatter queries to generate dynamic lists (e.g., "all sources tagged `owasp-llm:llm-01`").
- **Marp**: Generate presentations from wiki content when needed.

---

## 10. Content Aging Prevention (Lint Phase)

**Content aging is a critical risk for AI security wikis.** Attack techniques, mitigations, and vendor tools evolve rapidly. This section defines the "Lint" phase from Karpathy's LLM Wiki methodology.

### Content Aging Detection Strategy

The wiki uses **four complementary methods** to detect aging content:

1. **Date-based staleness**: Pages flagged by days since last update
2. **Source-based tracking**: External URLs monitored for changes
3. **Web search detection**: Periodic searches for newer developments
4. **Cross-reference validation**: Detecting contradictions and stale claims

### Topic Velocity Classification

| Velocity | Threshold | Examples |
|----------|-----------|----------|
| **High** (45 days) | Review monthly | Jailbreaking, prompt injection, new attack variants |
| **Medium** (90 days) | Review quarterly | Security controls, detection strategies |
| **Low** (180 days) | Review semi-annually | Foundational concepts, static taxonomies |

### Scheduled Maintenance Schedule

| Frequency | Action | Tool |
|-----------|--------|------|
| **Monthly** | Full health check | `wiki_health_check.py` |
| **Monthly** | Content freshness scan | `check_content_freshness.py --risk high` |
| **Weekly** | Check high-velocity pages | `check_content_freshness.py --risk critical` |
| **On Ingest** | LLM health-check | Ask LLM to review for contradictions, stale claims, missing pages |
| **Before Publishing** | Source verification | `check_external_sources.py --build-manifest` |

### LLM Health-Check Workflow

When running a LLM health-check, ask the LLM to:

1. **Check for contradictions** between pages
2. **Find stale claims** that newer sources have superseded
3. **Identify orphan pages** with no inbound links
4. **Find important concepts** mentioned but lacking their own page
5. **Detect missing cross-references** between related topics
6. **Identify data gaps** that could be filled with web searches
7. **Suggest new questions** to investigate and new sources to find

### Frontmatter Best Practices for Aging Detection

Add these fields to track content freshness:

```yaml
---
title: "Topic Name"
created: 2025-04-15
updated: 2025-04-15
next_review: 2025-05-15  # Scheduled review date
sources:
  - "raw/source-file.md"
  - "https://example.com/source"
---
```

### Automated Measures

1. **Run `check_content_freshness.py`** monthly to flag stale pages
2. **Track external URLs** with `check_external_sources.py`
3. **Generate web search queries** with `web_search_freshness.py`
4. **Integrate with CI/CD** using `--json` output for automation
5. **Add `next_review` dates** to frontmatter for planned reviews

### Response to Detected Staleness

When a page is flagged as stale:

1. Run web searches for the topic to find newer developments
2. Review external source URLs for updates or changes
3. Update the page with current information
4. Add new sources to the frontmatter
5. Update the `updated` date
6. Set `next_review` for the next planned review
7. Commit with descriptive message: "Refreshed Topic X with Y developments"

---

## 11. Schema Evolution

This schema will evolve. When you:
- Discover a new pattern of organization, update the conventions
- Find that a workflow step is missing, add it
- Notice that summaries are too granular or too coarse, adjust the principles

**Log all schema changes** in this file with a changelog section at the bottom.

---

### Changelog

| Date | Change |
|---|---|
| 2026-06-15 | **Content Aging Prevention**: Added `check_content_freshness.py`, `check_external_sources.py`, `web_search_freshness.py`, `wiki_health_check.py`; updated schema with Lint phase documentation |
| 2026-06-15 | Added `Anomaly Detection.md` (web-researched) and `Jailbreaking.md` to fill knowledge gaps; updated `_index.md` and `_taxonomy.md`; resolved all 4 remaining broken wikilinks |
| 2026-06-15 | Added `fix_broken_wikilinks.py` tool; fixed 166 broken wikilinks across 47 wiki pages, `_index.md`, and `_taxonomy.md`; documented broken link fixing workflow |
| 2026-06-15 | Migrated from kebab-case to APA-style filenames; added `rename_to_apastyle.py` tool; updated naming convention documentation |
| 2025-06-15 | Added `aliases` to required frontmatter; added `add_aliases_from_wikilinks.py` tool documentation |
| 2025-05-02 | Initial schema created for AI Security LLM Wiki |

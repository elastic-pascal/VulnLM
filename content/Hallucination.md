---
title: Hallucination
tags:
- category:llm-vulnerability
- attack-type:hallucination
- owasp-llm: LLM09:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm09-2025-misinformation.md
aliases:
- Hallucination
---


# Hallucination

## Overview

**Hallucination** is when an LLM generates content that seems accurate but is fabricated. This is the primary mechanism behind [[Misinformation (LLM09:2025)]] [1].

## How Hallucinations Occur

LLMs fill gaps in their training data using statistical patterns rather than true understanding. As a result:

1. The model may produce answers that **sound correct** but are **completely unfounded**.
2. Generated content appears credible even when factually wrong.
3. The model cannot distinguish between real knowledge and statistical likelihood.

## Types of Hallucination

### Factual Hallucination
- Producing incorrect facts, dates, names, or statistics.
- Example: Fabricating non-existent legal precedents in legal reasoning tasks.

### Source Hallucination
- Citing non-existent sources, papers, or references.
- Creating fake citations that appear authoritative.

### Code Hallucination
- Suggesting non-existent libraries, packages, or API functions.
- Example: Proposing insecure third-party libraries that don't exist.
- Can be weaponized by attackers who publish malicious packages with hallucinated names.

### Contextual Hallucination
- Misrepresenting the complexity or consensus of topics.
- Example: Suggesting scientific uncertainty where there is established consensus.

## Impact

Hallucinations can lead to:
- **Security breaches** — through integration of hallucinated code or packages
- **Legal liability** — when fabricated information is used in decisions
- **Reputational damage** — when users discover LLM outputs are unreliable
- **Operational disruption** — when decisions based on hallucinated information fail

## Relation to Other Techniques

- Hallucination is exploited in the [[Misinformation Attack Scenarios]] where attackers publish malicious packages with commonly hallucinated names.
- Related to [[Data and Model Poisoning Overview]] — poisoned data can increase hallucination rates.
- Exacerbated by [[Overreliance on LLMs]] when users don't verify outputs.

## Related
- [[Misinformation (LLM09:2025)]]
- [[Overreliance on LLMs]]
- [[Misinformation Mitigations]]
- [[Misinformation Attack Scenarios]]

## Sources
- `raw/llm09-2025-misinformation.md`

---
title: Overreliance on LLMs
tags:
- category:llm-vulnerability
- attack-type:overreliance
- owasp-llm: LLM09:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm09-2025-misinformation.md
aliases:
- Overreliance on LLMs
- overreliance-on-llms
---



# Overreliance on LLMs

## Overview

**Overreliance** occurs when users place excessive trust in LLM-generated content, failing to verify its accuracy [1]. This vulnerability exacerbates the impact of [[Misinformation (LLM09:2025)]], as users may integrate incorrect data into critical decisions or processes without adequate scrutiny.

## How Overreliance Manifests

1. **Accepting outputs without verification** — Users treat LLM outputs as authoritative without cross-checking.
2. **Automated integration** — LLM outputs are automatically fed into downstream systems without human review.
3. **Delegation of expertise** — Users delegate expert-level decisions to LLMs without understanding their limitations.

## Consequences

- Users integrate incorrect data into **critical decisions** or **processes**.
- Decisions based on [[Hallucination]] are treated as factual.
- Security risks increase when hallucinated code is deployed without review.
- Legal liability arises when LLM-based decisions cause harm.

## Relationship to Other Vulnerabilities

- Overreliance is a force multiplier for [[Misinformation (LLM09:2025)]] — even moderate misinformation rates cause severe damage when users don't verify.
- Enables [[Excessive Agency (LLM06:2025)]] — agents with high autonomy can act on hallucinated information.
- Related to [[Improper Output Handling]] — outputs are used downstream without validation.
- Contributes to [[System Prompt Leakage (LLM07:2025)]] when users trust LLM-revealed information.

## Mitigation

See [[Misinformation Mitigations]] for strategies including:
- Cross-verification and human oversight
- Automatic validation mechanisms
- Risk communication to users
- Training and education on LLM limitations

## Related
- [[Misinformation (LLM09:2025)]]
- [[Hallucination]]
- [[Misinformation Mitigations]]
- [[Excessive Agency (LLM06:2025)]]
- [[Improper Output Handling]]

## Sources
- `raw/llm09-2025-misinformation.md`

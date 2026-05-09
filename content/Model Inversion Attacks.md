---
title: Model Inversion Attacks
tags:
- category:model-extraction
- attack-type:inversion
- owasp-llm: LLM02
- mitre-atlas: A01 - Data Leakage
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm02-2025-sensitive-information-disclosure.md
aliases:
- Model Inversion Attacks
- model-inversion-attacks
---



# Model Inversion Attacks

## Overview

Model inversion attacks extract sensitive information from a trained LLM by probing its outputs and reconstructing training data or internal parameters. When training data is disclosed through model outputs, attackers can use inversion techniques to extract proprietary information, reverse-engineer models, or bypass security controls [1].

## Attack Mechanics

1. The attacker queries the model with carefully crafted inputs.
2. The model's responses reveal patterns or partial training data.
3. The attacker aggregates responses to reconstruct sensitive inputs or model internals.
4. Extracted data can be used for further attacks (credential reuse, social engineering, competitive intelligence).

## Notable Example: Proof Pudding (CVE-2019-20634)

The **Proof Pudding** attack (CVE-2019-20634) demonstrated that disclosed training data could facilitate model extraction and inversion, allowing attackers to circumvent security controls in machine learning algorithms and bypass email filters [1].

## Detection

- Monitor for unusually specific or repetitive outputs that resemble training data.
- Implement output filtering to detect potential PII, credentials, or proprietary content.
- Log and audit model queries for adversarial patterns.

## Mitigations

- [[Sensitive Data Sanitization]] — remove sensitive content from training corpora
- [[Differential Privacy in LLMs]] — add noise to prevent exact reconstruction
- [[Access Controls for LLMs]] — limit data access at runtime
- Apply output filters and content scanning

## Related

- [[Sensitive Information Disclosure (LLM02:2025)]] — parent vulnerability category
- [[Proof Pudding Attack (CVE-2019-20634)]] — specific inversion case study

## Sources

- `raw/llm02-2025-sensitive-information-disclosure.md`

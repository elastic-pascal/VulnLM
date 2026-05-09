---
title: Sensitive Data Sanitization
tags:
- category:mitigation
- attack-type:defensive
- owasp-llm: LLM02
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm02-2025-sensitive-information-disclosure.md
aliases:
- Sensitive Data Sanitization
- sensitive-data-sanitization
---



# Sensitive Data Sanitization

## Overview

Sensitive data sanitization prevents user data from entering the training model by scrubbing, masking, or redacting sensitive content before it is used in training [1]. This is a foundational mitigation against [[Sensitive Information Disclosure (LLM02:2025)]].

## Techniques

| Technique | Description |
|---|---|
| **Scrubbing** | Remove sensitive content entirely from training corpora |
| **Masking** | Replace sensitive tokens with placeholders (e.g., `[REDACTED]`) |
| **Tokenization** | Preprocess inputs to detect and redact confidential content via pattern matching |
| **Input Validation** | Detect and filter potentially harmful or sensitive data before it reaches the model |

## Implementation

- **Pre-training**: Scan and sanitize all data sources before model training.
- **Runtime**: Apply input validation and output filtering to prevent accidental disclosure.
- **Policy enforcement**: Provide clear Terms of Use allowing users to opt out of data inclusion in training [1].

## Limitations

- Sanitization can be imperfect — some sensitive patterns may slip through.
- Sanitization alone does not protect against [[Prompt Injection]] or [[Model Inversion Attacks]].
- Over-sanitization can degrade model quality and usefulness.

## Related

- [[Sensitive Information Disclosure (LLM02:2025)]] — the vulnerability this mitigates
- [[Access Controls for LLMs]] — complementary control layer
- [[Differential Privacy in LLMs]] — alternative privacy-preserving technique

## Sources

- `raw/llm02-2025-sensitive-information-disclosure.md`

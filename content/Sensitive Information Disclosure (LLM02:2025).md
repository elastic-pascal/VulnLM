---
title: Sensitive Information Disclosure (LLM02:2025)
tags:
- category:data-leakage
- attack-type:disclosure
- owasp-llm:LLM02:2025
- mitre-atlas: A01 - Data Leakage
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm02-2025-sensitive-information-disclosure.md
aliases:
- Sensitive Information Disclosure
- Sensitive Information Disclosure (LLM02:2025)
- sensitive-information-disclosure-llm022025
---



# Sensitive Information Disclosure (LLM02:2025)

## Overview

Sensitive information disclosure occurs when an LLM unintentionally exposes confidential data through its output. This includes personal identifiable information (PII), financial details, health records, confidential business data, security credentials, proprietary algorithms, and source code [1].

LLMs embedded in applications are especially vulnerable because they interact with live data, user inputs, and backend systems. Poorly configured outputs, inadequate data sanitization, or negligent training data inclusion can all lead to disclosure.

## Data Types at Risk

| Data Category | Examples |
|---|---|
| Personal Identifiable Information (PII) | Names, SSNs, addresses, emails |
| Financial Data | Credit card numbers, bank accounts |
| Health Records | Medical histories, diagnoses |
| Business Secrets | Trade secrets, strategies, contracts |
| Credentials | API keys, passwords, tokens |
| Proprietary Data | Training data, model architecture, source code |

## Attack Vectors

- **Inversion attacks**: Attackers extract training data or reconstruct inputs from model outputs. See [[Model Inversion Attacks]] for details.
- **Prompt injection**: Bypassing system prompts to force the model to reveal restricted information.
- **System prompt leakage**: Extracting system prompts that contain embedded sensitive information. See [[System Prompt Leakage (LLM07:2025)]] for details.
- **Training data leakage**: Negligent data inclusion in training corpora leads to memorization and regurgitation.
- **Misconfigured access controls**: Overly permissive model access to external data sources.

## Impact

- Unauthorized data access
- Privacy violations and regulatory breaches (GDPR, HIPAA)
- Intellectual property theft
- Reputation damage and loss of user trust

## Mitigations

- [[Sensitive Data Sanitization]] — scrub or mask sensitive content before training
- [[Access Controls for LLMs]] — principle of least privilege for data and model access
- [[Differential Privacy in LLMs]] — add noise to prevent reverse-engineering
- [[Sensitive Data Sanitization]] — preprocess inputs to detect and redact confidential content

## Related

- [[Prompt Injection]] — often used to bypass disclosure safeguards
- [[Model Inversion Attacks]] — specific extraction technique
- [[Proof Pudding Attack (CVE-2019-20634)]] — real-world inversion example
- [[Data and Model Poisoning Overview]] — related training-data integrity threat

## Sources

- `raw/llm02-2025-sensitive-information-disclosure.md`

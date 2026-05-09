---
title: Dataset Poisoning via Supply Chain
tags:
- category:llm-supply-chain
- attack-type:data-poisoning
- owasp-llm: LLM03:2025, LLM04:2025
- mitre-atlas: AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- Dataset Poisoning via Supply Chain
---


# Dataset Poisoning via Supply Chain

## Overview

Dataset poisoning via the supply chain occurs when attackers compromise publicly available or third-party datasets used for training or fine-tuning LLMs. Unlike direct poisoning (where an attacker injects data into their own training pipeline), supply chain poisoning exploits trust in external data sources. The poisoned data creates backdoors or biases that activate under specific triggers, subtly influencing model behavior in the attacker's favor.

## Attack Mechanics

1. **Public dataset compromise** — An attacker poisons publicly available datasets that are widely used for fine-tuning
2. **Targeted backdoor insertion** — Poisoned data creates backdoors that activate under specific triggers (e.g., certain phrases, contexts, or domains)
3. **Bias introduction** — Poisoned data subtly favors certain companies, entities, or outcomes in different markets
4. **Data laundering** — Poisoned data is mixed with legitimate data to avoid detection during quality checks

## Examples

- **Scenario #12** — An attacker poisons publicly available datasets to create a backdoor when fine-tuning models. The backdoor subtly favors certain companies in different markets, creating an economic advantage for the attacker while remaining undetectable during standard evaluation

## Variants

- [[Data and Model Poisoning Overview]] (LLM04:2025) — comprehensive poisoning techniques
- [[Training Data Poisoning Techniques]] — Split-View, Frontrunning poisoning
- [[Backdoor Implantation via Poisoning]] — Trigger-based backdoors via poisoning
- [[Sleeper Agent Models]] — Poisoning that persists through safety training
- [[LLM Supply Chain Overview]] — broader context
- [[Compromised Pre-trained Models]] — poisoned datasets create compromised models

## Mitigations

- Vet data sources and suppliers carefully; only use trusted sources
- Implement anomaly detection and adversarial robustness tests on supplied data
- Use data provenance tracking and integrity verification
- Apply statistical analysis to detect distribution anomalies in training data
- Conduct [[AI Red Teaming for Model Selection]] to identify backdoor triggers
- Maintain data lineage in [[SBOM & AI BOM for LLMs]]

## Related

- [[LLM Supply Chain Overview]]
- [[Data and Model Poisoning Overview]] (LLM04:2025)
- [[Compromised Pre-trained Models]]

## Sources

- `raw/llm03-2025-supply-chain.md`
- [OWASP LLM04:2025 — Data and Model Poisoning](https://genai.owasp.org/llmrisk/llm042025-data-and-model-poisoning/)
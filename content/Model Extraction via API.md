---
title: Model Extraction via API
tags:
- category:model-theft
- attack-type:extraction
- attack-type:api-abuse
- owasp-llm: LLM10:2025
- mitre-atlas: AML.T0024
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Model Extraction via API
- model-extraction-via-api
---



# Model Extraction via API

## Overview

Model Extraction via API is an attack technique where attackers query the model API using carefully crafted inputs and [[Prompt Injection]] techniques to collect sufficient outputs to replicate a partial model or create a shadow model. This not only poses risks of intellectual property theft but also undermines the integrity of the original model.

## Attack Mechanics

1. **API Discovery**: The attacker identifies the target LLM API and its endpoints
2. **Query Crafting**: The attacker sends carefully designed inputs to probe model behavior
3. **Output Collection**: The attacker systematically collects input-output pairs
4. **Shadow Model Creation**: The collected data is used to train a partial or functional replica
5. **Exploitation**: The shadow model can be used for unauthorized inference, bypassing access controls

## Technical Details

- **Gradient Extraction**: Using output probabilities (logits/logprobs) to approximate model gradients
- **Behavioral Cloning**: Mimicking the model's behavior patterns through extensive querying
- **Prompt Injection Combination**: Using [[Direct Prompt Injection]] to extract internal state or bypass safeguards
- **Logprobs Harvesting**: Exploiting exposed logprobs to reverse-engineer model weights

## Impact

- **Intellectual Property Theft**: Partial or full replication of proprietary models
- **Service Bypass**: The shadow model can be used to bypass rate limiting, authentication, or usage controls
- **Competitive Disadvantage**: Competitors can replicate the model's capabilities without the investment
- **Reputation Damage**: Loss of trust if proprietary models are known to be extractable

## Related Attacks

- [[Model Inversion Attacks]] — Extracting training data through model queries
- [[Functional Model Replication]] — Creating a functional equivalent via synthetic data
- [[Side-Channel Attacks on LLMs]] — Harvesting architectural information

## Mitigations

- Restrict or obfuscate the exposure of `logit_bias` and `logprobs` in API responses
- Implement [[Rate Limiting for LLMs]] to limit the number of queries an attacker can make
- Use [[Watermarking in LLMs]] to detect unauthorized use of model outputs
- Implement [[Access Controls for LLMs]] with strong authentication and authorization
- Monitor for unusual query patterns indicative of extraction attempts

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Functional Model Replication]]
- [[Side-Channel Attacks on LLMs]]
- [[Model Inversion Attacks]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`
- MITRE ATLAS: AML.T0024 (Exfiltration via ML Inference API)
- AVID-2023-V009 (moohax & monoxgas)
- arXiv:2403.06634 (Stealing Part of a Production Language Model)

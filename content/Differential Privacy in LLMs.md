---
title: Differential Privacy in LLMs
tags:
- category:mitigation
- attack-type:defensive
- owasp-llm:LLM02:2025
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm02-2025-sensitive-information-disclosure.md
aliases:
- Differential Privacy in LLMs
---


# Differential Privacy in LLMs

## Overview

Differential privacy adds controlled noise to model training data or outputs, making it difficult for attackers to reverse-engineer individual data points or reconstruct training inputs [1]. This is a privacy-preserving technique that reduces the risk of [[Model Inversion Attacks]] and [[Sensitive Information Disclosure (LLM02:2025)]].

## How It Works

- During training, random noise is injected into gradients or model outputs.
- The noise is calibrated so that the presence or absence of any single data point does not significantly affect the model's behavior.
- The privacy budget (ε, epsilon) controls the trade-off between privacy and model utility.

## Techniques

| Technique | Description |
|---|---|
| **Differential Privacy (DP)** | Adds noise to gradients during training (e.g., DP-SGD) |
| **Federated Learning** | Trains models across decentralized devices without centralizing data |
| **Homomorphic Encryption** | Enables secure data analysis on encrypted data without decryption |

## Trade-offs

- **Privacy vs. Accuracy**: Higher privacy (lower ε) reduces model quality.
- **Computational Cost**: DP training is more computationally expensive.
- **Utility Loss**: Overly aggressive noise can render the model useless for its intended purpose.

## Related

- [[Sensitive Information Disclosure (LLM02:2025)]] — the vulnerability this mitigates
- [[Sensitive Data Sanitization]] — alternative/complementary technique
- [[Access Controls for LLMs]] — defense-in-depth approach

## Sources

- `raw/llm02-2025-sensitive-information-disclosure.md`

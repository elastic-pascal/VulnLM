---
title: AI Red Teaming for Model Selection
tags:
- category:llm-supply-chain
- attack-type:mitigation
- owasp-llm: LLM03:2025
- mitre-atlas: AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- AI Red Teaming for Model Selection
---


# AI Red Teaming for Model Selection

## Overview

AI Red Teaming for model selection is the practice of actively testing third-party models before adoption. Unlike relying on published benchmarks (which can be gamed), red teaming evaluates models in the specific use cases and contexts they will be deployed in. This is a critical mitigation for supply chain risks because it reveals vulnerabilities that static analysis and benchmarks miss.

## Why Published Benchmarks Are Insufficient

- **Benchmark gaming** — Models can be fine-tuned to score highly on safety benchmarks while retaining targeted vulnerabilities
- **Domain-specific risks** — A model may be safe in general use but vulnerable in a specific domain (e.g., insurance, healthcare)
- **Trigger-based attacks** — Poisoned models may only activate backdoors under specific triggers that benchmarks don't test
- **Context-dependent vulnerabilities** — Models may be vulnerable to attacks that only manifest in production environments

## Red Teaming Methodology

1. **Use-case specific testing** — Evaluate the model in the exact contexts it will be used
2. **Adversarial prompting** — Attempt to trigger backdoors, extract sensitive data, or bypass safety features
3. **Prompt injection testing** — Test for [[Prompt Injection]] vulnerabilities
4. **Data exfiltration testing** — Attempt to extract training data or model parameters
5. **Jailbreaking attempts** — Test for [[Jailbreaking]] vulnerabilities
6. **Supply chain verification** — Verify model provenance and integrity before testing

## Examples

- **Decoding Trust** — A Trustworthy AI benchmark for LLMs, but models can be fine-tuned to bypass published benchmarks
- **Scenario #3** — An attacker fine-tunes a popular model to score highly on safety benchmarks but has very targeted triggers. Red teaming would reveal these triggers in the specific use case
- **PoisonGPT** — Bypassed Hugging Face safety features; comprehensive red teaming would have detected the manipulation

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[Model Provenance & Verification]] — complementary verification
- [[Data and Model Poisoning Overview]] (LLM04:2025) — red teaming can detect poisoning

## Mitigations

- Apply comprehensive AI Red Teaming when selecting third-party models
- Don't rely solely on published benchmarks
- Test models in your specific use cases
- Use extensive red teaming as part of the adoption decision
- Implement anomaly detection and adversarial robustness tests
- Consider red teaming as part of regular MLOps and LLM pipelines

## Related

- [[LLM Supply Chain Overview]]
- [[Compromised Pre-trained Models]]
- [[Model Provenance & Verification]]

## Sources

- `raw/llm03-2025-supply-chain.md`
- [Decoding Trust — Trustworthy AI benchmark for LLMs](https://huggingface.co/spaces/HuggingFaceH4/deci-benchmark)
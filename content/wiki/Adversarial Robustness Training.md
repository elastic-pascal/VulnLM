---
title: Adversarial Robustness Training
tags:
- category/mitigation
- attack-type/defense
- owasp-llm/LLM01:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm01-2025-prompt-injection.md
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Adversarial Robustness Training
---


# Adversarial Robustness Training

## Overview

Adversarial Robustness Training (ART) involves training LLMs to resist manipulation through adversarial inputs, including prompt injection attacks, jailbreaking attempts, and other adversarial techniques. The goal is to produce models that maintain desired behavior even when subjected to malicious inputs designed to subvert their operations.

## Training Approaches

### Adversarial Fine-Tuning
- Fine-tune models on datasets containing adversarial examples
- Train models to recognize and resist prompt injection attempts
- Incorporate red teaming results into training data

### Reinforcement Learning from Adversarial Feedback (RLAF)
- Use adversarial attacks to generate negative reward signals
- Train models to avoid behaviors triggered by adversarial inputs
- Combine with RLHF for robust safety training

### Robustness Benchmarking
- Regularly test models against evolving attack techniques
- Use automated red teaming to generate adversarial training data
- Maintain adversarial robustness metrics as part of model evaluation

## Defense Applications

### Prompt Injection Resistance
- Train models to distinguish between user input and system instructions
- Teach models to recognize manipulation patterns in prompts
- Improve resistance to indirect and multimodal prompt injection

### Model Protection
- Defend against [[Model Extraction via API]] by training to resist query-based cloning
- Protect against [[Functional Model Replication]] through adversarial output patterns
- Enhance [[Watermarking in LLMs]] techniques to survive adversarial modifications

## Limitations

- Adversarial training may reduce model utility or generalization
- New attack techniques can emerge faster than training cycles
- Trade-off between robustness and performance metrics
- May require continuous updates as attack methods evolve

## Related Techniques

- [[Data Poisoning Mitigations]] — Protect training data integrity
- [[Model Provenance & Verification]] — Ensure training data authenticity
- [[AI Red Teaming for Model Selection]] — Identify robust models before deployment

## Sources

- `raw/llm01-2025-prompt-injection.md`
- `raw/llm10-2025-unbounded-consumption.md`

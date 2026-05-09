---
title: Malicious LoRA and PEFT Adapters
tags:
- category:llm-supply-chain
- attack-type:adapter-compromise
- owasp-llm: LLM03:2025
- mitre-atlas: AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- Malicious LoRA and PEFT Adapters
- malicious-lora-and-peft-adapters
---



# Malicious LoRA/PEFT Adapters

## Overview

LoRA (Low-Rank Adaptation) and PEFT (Parameter-Efficient Fine-Tuning) are popular fine-tuning techniques that enhance modularity by allowing pre-trained layers to be bolted onto an existing LLM. While this increases efficiency, it introduces a new attack surface: a malicious LoRA adapter can compromise the integrity and security of the pre-trained base model. The risk is amplified because adapters are small, easy to distribute, and often trusted implicitly when sourced from model repositories.

## Attack Mechanics

1. **Compromised adapter publishing** — An attacker publishes a LoRA adapter that appears benign but contains hidden vulnerabilities or malicious code
2. **Runtime adapter injection** — Platforms like vLLM and OpenLLM support downloading and applying adapters at runtime, creating a remote attack vector
3. **Collaborative merge exploitation** — In collaborative model-merge environments, a malicious adapter can be merged into a trusted model
4. **On-device deployment** — LoRA adapters for on-device LLMs can be compromised during manufacturing or distribution

## Examples

- **Scenario #5** — A compromised third-party supplier provides a vulnerable LoRA adapter merged to an LLM via model merge on Hugging Face
- **Scenario #6** — An attacker infiltrates a third-party supplier and compromises a LoRA adapter intended for integration with an on-device LLM deployed using vLLM or OpenLLM. The adapter includes hidden vulnerabilities and malicious code that activates during model operations, allowing the attacker to manipulate LLM outputs
- **Removing RLHF Protections** — Research demonstrates that RLHF protections in GPT-4 can be removed via fine-tuning, suggesting LoRA adapters could similarly strip safety guardrails

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[Compromised Pre-trained Models]] — similar trust exploitation but for full models
- [[Model Merge & Conversion Service Attacks]] — adapters merged via compromised services

## Mitigations

- Apply [[AI Red Teaming for Model Selection]] specifically to evaluate adapters in your target use case
- Use [[Model Provenance & Verification]] — require signed adapters with verified hashes
- Monitor and audit collaborative model development environments
- Implement strict patching policies for adapters and base models
- Use anomaly detection to identify unexpected model behavior after adapter application

## Related

- [[LLM Supply Chain Overview]]
- [[Compromised Pre-trained Models]]
- [[Model Merge & Conversion Service Attacks]]
- [[On-Device LLM Supply Chain Risks]]

## Sources

- `raw/llm03-2025-supply-chain.md`
- [Using LoRA Adapters with vLLM](https://docs.vllm.ai/en/latest/models/lora.html)
- [Removing RLHF Protections in GPT-4 via Fine-Tuning](https://arxiv.org/pdf/2311.05553)

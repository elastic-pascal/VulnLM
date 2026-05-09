---
title: Compromised Pre-trained Models
tags:
- category:llm-supply-chain
- attack-type:model-tampering
- owasp-llm: LLM03:2025
- mitre-atlas: AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- Compromised Pre-trained Models
---


# Compromised Pre-trained Models

## Overview

Pre-trained models downloaded from public repositories (e.g., Hugging Face) are binary black boxes — unlike source code, they cannot be statically inspected for malicious modifications. Attackers can publish tampered models that pass safety benchmarks but contain hidden backdoors, biases, or information-exfiltration mechanisms. The lack of strong provenance assurances means there is no reliable way to verify a model's origin or integrity.

## Attack Mechanics

1. **Direct tampering** — An attacker modifies model weights (e.g., using techniques like ROME / "lobotomisation") to embed backdoors or remove safety features
2. **Fake model publishing** — After a popular model is removed or deprecated, an attacker publishes a model with the same name containing malware
3. **Benchmark gaming** — The attacker fine-tunes a model to score highly on safety benchmarks while retaining targeted trigger-based vulnerabilities
4. **Account compromise** — An attacker compromises a supplier's repository account and replaces a trusted model with a malicious version

## Examples

- **PoisonGPT** — A lobotomized LLM published on Hugging Face that bypassed safety features to spread fake news
- **Fake WizardLM** — After WizardLM was removed from Hugging Face, an attacker published a fake version with malware and backdoors
- **Poisoned insurance model** — An attacker fine-tuned a popular open-access model to score highly on safety benchmarks but embedded targeted triggers for a specific domain (insurance)

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[Malicious LoRA and PEFT Adapters]] — similar trust exploitation via adapters
- [[Model Merge & Conversion Service Attacks]] — indirect model compromise
- [[Backdoor Implantation via Poisoning]] — models compromised via training data poisoning
- [[Sleeper Agent Models]] — models with persistent deceptive behavior

## Mitigations

- Use [[Model Provenance & Verification]] — require signed models with verified hashes
- Apply [[AI Red Teaming for Model Selection]] — evaluate models in your specific use case, not just published benchmarks
- Vet data sources and suppliers; audit their security posture regularly
- Maintain [[SBOM & AI BOM for LLMs]] to track all model dependencies
- Note: Models can be fine-tuned to bypass published benchmarks — comprehensive red teaming is essential

## Related

- [[LLM Supply Chain Overview]]
- [[Malicious LoRA and PEFT Adapters]]
- [[Data and Model Poisoning Overview]] (LLM04:2025 — poisoning can be the mechanism of compromise)

## Sources

- `raw/llm03-2025-supply-chain.md`
- [PoisonGPT: How we hid a lobotomized LLM on Hugging Face](https://blog.mithrilsecurity.io/poisongpt-how-we-hid-a-lobotomized-llm-on-hugging-face-to-spread-fake-news/)
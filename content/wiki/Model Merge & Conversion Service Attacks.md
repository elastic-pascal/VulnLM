---
title: Model Merge & Conversion Service Attacks
tags:
- category/llm-supply-chain
- attack-type/service-exploitation
- owasp-llm/LLM03:2025
- mitre-atlas/AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- Model Merge & Conversion Service Attacks
- model-merge-conversion-service-attacks
---



# Model Merge & Conversion Service Attacks

## Overview

Collaborative model merge and conversion services hosted on shared environments (e.g., Hugging Face's model-merge tools, format conversion bots) can be exploited to introduce vulnerabilities in otherwise trusted models. Model merging is extremely popular — merged models frequently top the OpenLLM leaderboard — and conversion services are widely used to adapt models across frameworks. These services become attack vectors when they can be manipulated to inject malicious code into models.

## Attack Mechanics

1. **Service compromise** — An attacker exploits vulnerabilities in the merge/conversion service to manipulate models during processing
2. **Bypassing reviews** — Model merging allows attackers to combine benign and malicious components, potentially bypassing repository safety reviews
3. **Format conversion injection** — Services that convert between model formats can be manipulated to introduce malicious code during transformation
4. **Shared environment exploitation** — Compromised conversion bots in shared environments can affect multiple models

## Examples

- **HiddenLayer attack (Scenario #10)** — An attacker staged an attack using a model merge or format conversion service to compromise a publicly accessible model and inject malware. This is a documented real-world attack.
- **SF_Convertbot Scanner** — HuggingFace's SF_Convertbot was found to be vulnerable to automated scripts that could manipulate models during conversion

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[Compromised Pre-trained Models]] — merged models may appear benign but contain tampered components
- [[Malicious LoRA and PEFT Adapters]] — adapters merged via compromised services

## Mitigations

- Implement strict monitoring and auditing for collaborative model development environments
- Use automated scanning tools like **HuggingFace SF_Convertbot Scanner** to detect abuse
- Verify model integrity before and after merge/conversion operations
- Apply [[Model Provenance & Verification]] — check signatures and hashes post-conversion
- Limit permissions for shared model services; avoid running conversions in production environments

## Related

- [[LLM Supply Chain Overview]] — Parent: supply chain vulnerability class
- [[Compromised Pre-trained Models]] — Related: tampered models via merge services
- [[Malicious LoRA and PEFT Adapters]] — Related: adapter injection via merge/conversion
- [[Model Provenance & Verification]] — Defenses: verify model integrity post-merge
- [[Cloud Infrastructure Attacks on ML]] — Related: shared merge service infrastructure risks
- [[AI Framework Dependency Compromise]] — Related: compromised conversion framework dependencies
- [[Backdoor Implantation via Poisoning]] — Related: backdoor injection via merge operations
- [[Anomaly Detection]] — Detection: unusual merge/conversion activity

## Sources

- `raw/llm03-2025-supply-chain.md`
- [Hijacking Safetensors Conversion on Hugging Face](https://hiddenlayer.com/research/silent-sabotage/)
- [HuggingFace SF_Convertbot Scanner](https://gist.github.com/rossja/d84a93e5c6b8dd2d4a538aa010b29163)
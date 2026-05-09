---
title: LLM Supply Chain Overview
tags:
- category:llm-supply-chain
- attack-type:supply-chain-compromise
- owasp-llm: LLM03:2025
- mitre-atlas: AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- LLM Supply Chain Overview
---


# LLM Supply Chain Overview

## Overview

LLM supply chains encompass every external dependency in the lifecycle of an AI system: pre-trained models, fine-tuning adapters (LoRA/PEFT), datasets, deployment platforms, collaborative services, and cloud infrastructure. Unlike traditional software supply chains that focus on code and packages, the LLM supply chain introduces trust in **binary black-box models** — artifacts that cannot be statically inspected and may contain hidden biases, backdoors, or malicious features.

## Attack Mechanics

LLM supply chain attacks exploit the inherent trust placed in:
- **Third-party model repositories** (e.g., Hugging Face) — no provenance guarantees
- **Fine-tuning techniques** (LoRA, PEFT) — modular but unverified adapters
- **Collaborative services** (model merging, format conversion) — shared environments
- **Cloud infrastructure** — shared resources, firmware, virtualization layers
- **Public datasets** — unverified training data

The attack surface is broader than traditional software because models are opaque, benchmarks can be gamed, and the ecosystem lacks standard verification mechanisms like code signing.

## Examples

- **PoisonGPT** — lobotomized LLM published on Hugging Face to spread misinformation
- **Shadow Ray** — five vulnerabilities exploited in the Ray AI framework
- **LeftOvers** — GPU memory leakage recovering sensitive LLM data
- **Fake WizardLM** — malware-laden model published under a well-known name after the original was removed

## Variants

- [[Compromised Pre-trained Models]]
- [[Malicious LoRA and PEFT Adapters]]
- [[Model Merge & Conversion Service Attacks]]
- [[AI Framework Dependency Compromise]]
- [[Cloud Infrastructure Attacks on ML]]
- [[On-Device LLM Supply Chain Risks]]
- [[Dataset Poisoning via Supply Chain]]
- [[Data and Model Poisoning Overview]] (LLM04:2025) — poisoning attacks on training data
- [[Backdoor Implantation via Poisoning]] — trigger-based backdoors
- [[Sleeper Agent Models]] — models with persistent deceptive behavior
- [[Malicious Pickling Attacks]] — deserialization attacks in model loading

## Mitigations

- Apply [[SBOM & AI BOM for LLMs]] for full component inventory
- Implement [[Model Provenance & Verification]] with signing and hashing
- Conduct [[AI Red Teaming for Model Selection]] before adoption
- Maintain patching policies and vet suppliers continuously
- Use anomaly detection and adversarial robustness tests in MLOps pipelines

## Related

- [[LLM Supply Chain Overview]]
- [[Compromised Pre-trained Models]]
- [[Data and Model Poisoning Overview]] (LLM04:2025 — overlapping concerns)

## Sources

- `raw/llm03-2025-supply-chain.md`
- [OWASP LLM03:2025 — Supply Chain](https://genai.owasp.org/llmrisk/llm032025-supply-chain/)
- [MITRE ATLAS AML.T0010 — ML Supply Chain Compromise](https://atlas.mitre.org/techniques/AML.T0010)
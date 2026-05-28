---
title: SBOM & AI BOM for LLMs
tags:
- category/llm-supply-chain
- attack-type/mitigation
- owasp-llm/LLM03:2025
- mitre-atlas/AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- SBOM & AI BOM for LLMs
- sbom-ai-bom-for-llms
---



# SBOM & AI BOM for LLMs

## Overview

A Software Bill of Materials (SBOM) is an inventory of all software components in a system. For LLMs, this concept extends to **AI BOMs** and **ML SBOMs** — emerging standards that inventory models, datasets, adapters, dependencies, and licensing information. SBOMs enable detection of vulnerabilities, license compliance, and supply chain transparency.

## Why Traditional SBOMs Are Insufficient for LLMs

- **Models are binary black boxes** — Cannot be inspected like source code
- **Datasets are untracked** — Training data provenance is rarely documented
- **Adapters are ephemeral** — LoRA/PEFT adapters are often not tracked in dependency management
- **Licenses are complex** — AI development involves diverse software and dataset licenses with varying legal requirements

## SBOM Components for LLMs

1. **Model inventory** — All pre-trained models, fine-tuned models, and adapters
2. **Dataset inventory** — Training data sources with provenance tracking
3. **Dependency inventory** — Frameworks, libraries, and tools used in development
4. **License inventory** — Software licenses, dataset licenses, and model licenses
5. **Vendor information** — Suppliers, T&Cs, and privacy policies
6. **Integrity information** — Hashes, signatures, and verification status

## Examples

- **OWASP CycloneDX** — An emerging format for AI BOMs and ML SBOMs
- **Hugging Face model cards** — Partial provenance information, but not machine-readable BOMs
- **PyPi package inventory** — Traditional SBOM for Python dependencies

## Variants

- [[Model Provenance & Verification]] — complementary verification techniques
- [[AI Framework Dependency Compromise]] — SBOMs help detect compromised dependencies

## Mitigations

- Maintain an up-to-date SBOM using OWASP CycloneDX or similar tools
- Include AI-specific components: models, datasets, adapters
- Conduct regular audits of all software, tools, and datasets
- Use automated license management tools for real-time monitoring
- Train teams on licensing models and compliance requirements
- Integrate SBOM generation into MLOps pipelines
- Use SBOMs to detect and alert for new vulnerabilities quickly

## Related

- [[LLM Supply Chain Overview]] — Parent: supply chain vulnerability class
- [[Model Provenance & Verification]] — Complementary: verify model integrity alongside inventory
- [[AI Framework Dependency Compromise]] — Related: SBOMs track compromised dependencies
- [[Compromised Pre-trained Models]] — Related: inventory helps detect tampered models
- [[Malicious LoRA and PEFT Adapters]] — Related: adapter inventory in AI BOMs
- [[On-Device LLM Supply Chain Risks]] — Related: on-device model inventory
- [[Model Merge & Conversion Service Attacks]] — Related: merged model provenance tracking
- [[Data and Model Poisoning Overview]] — Related: dataset provenance tracking
- [[Anomaly Detection]] — Detection: unusual component installation patterns
- [[Quota Management for LLMs]] — Related: inventory for API usage tracking

## Sources

- `raw/llm03-2025-supply-chain.md`
- [OWASP CycloneDX](https://cyclonedx.org/)
- [A06:2021 — Vulnerable and Outdated Components](https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/)
---
title: AI Framework Dependency Compromise
tags:
- category/llm-supply-chain
- attack-type/dependency-compromise
- owasp-llm/LLM03:2025
- mitre-atlas/AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- AI Framework Dependency Compromise
---


# AI Framework Dependency Compromise

## Overview

AI development relies on a complex ecosystem of Python libraries, frameworks, and dependencies. Traditional software supply chain attacks — package hijacking, typosquatting, dependency confusion — apply directly to AI infrastructure. Compromising a single dependency in the AI development environment can lead to model theft, data exfiltration, or full system compromise. The risk is amplified because AI environments often have access to sensitive training data and valuable models.

## Attack Mechanics

1. **Package registry exploitation** — Attackers exploit vulnerabilities in package registries (PyPi) to upload compromised packages
2. **Dependency confusion** — An attacker publishes an internal package name publicly, causing systems to download the malicious version
3. **Typosquatting** — Packages with similar names to popular AI libraries are published with malware
4. **Framework vulnerabilities** — Exploiting CVEs in widely-used AI frameworks (e.g., Ray, PyTorch) to compromise infrastructure

## Examples

- **OpenAI data breach** — An attacker exploited a vulnerable Python library to compromise an LLM app. The attack involved tricking model developers into downloading a compromised PyTorch dependency with malware in a model development environment
- **Shadow Ray attack** — A sophisticated attack on the Ray AI framework used by many vendors to manage AI infrastructure. Five vulnerabilities were exploited in the wild, affecting many servers
- **PyPi package hijacking** — General pattern of compromising Python packages in the AI ecosystem

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[Cloud Infrastructure Attacks on ML]] — framework compromise can lead to cloud infrastructure compromise
- [[Data and Model Poisoning Overview]] (LLM04:2025) — compromised dependencies can be used to poison models

## Mitigations

- Apply OWASP Top 10 A06:2021 "Vulnerable and Outdated Components" mitigations — vulnerability scanning, management, and patching
- Use [[SBOM & AI BOM for LLMs]] to maintain an inventory of all dependencies
- Implement strict dependency pinning and automated scanning
- Apply controls in development environments with access to sensitive data
- Monitor for new CVEs and zero-day vulnerabilities affecting AI frameworks
- Use isolated environments for model development

## Related

- [[LLM Supply Chain Overview]] — Parent: supply chain vulnerability class
- [[Cloud Infrastructure Attacks on ML]] — Related: framework compromise leads to infrastructure compromise
- [[On-Device LLM Supply Chain Risks]] — Related: similar dependency risks on edge devices
- [[Malicious LoRA and PEFT Adapters]] — Related: compromised AI packages/adapters
- [[Compromised Pre-trained Models]] — Related: poisoned model dependencies
- [[Data and Model Poisoning Overview]] — Related: compromised dependencies poison training data
- [[Model Provenance & Verification]] — Defenses: verify dependency integrity
- [[Anomaly Detection]] — Detection: unusual dependency installation patterns
- [[Quota Management for LLMs]] — Related: monitor API usage from compromised dependencies
- [[Input Validation for LLMs]] — Related: validate inputs from compromised frameworks

## Sources

- `raw/llm03-2025-supply-chain.md`
- [Thousands of servers hacked due to insecurely deployed Ray AI framework](https://www.csoonline.com/article/2075540/thousands-of-servers-hacked-due-to-insecurely-deployed-ray-ai-framework.html)
- [A06:2021 — Vulnerable and Outdated Components](https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/)
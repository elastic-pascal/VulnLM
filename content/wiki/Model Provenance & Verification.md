---
title: Model Provenance & Verification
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
- Model Provenance & Verification
- model-provenance-verification
---



# Model Provenance & Verification

## Overview

Model provenance refers to the ability to verify the origin, history, and integrity of an AI model. Currently, there are no strong provenance assurances in published models — Model Cards and documentation provide information but offer no guarantees about origin. This section covers techniques for establishing trust in models despite the lack of inherent provenance guarantees.

## Attack Mechanics (What This Mitigates)

- **Fake model publishing** — Attackers publish models with the same name as popular models
- **Direct tampering** — Model weights are modified after publication
- **Repository compromise** — Supplier accounts are compromised and trusted models are replaced
- **Social engineering** — Attackers create similar-looking models and use social engineering to distribute them

## Verification Techniques

1. **Model signing** — Use cryptographic signatures to verify model integrity
2. **File hashing** — Maintain verified hashes of trusted models and check against them
3. **Third-party integrity checks** — Independent verification of model provenance
4. **Code signing** — Apply code signing for externally supplied code and adapters
5. **Vendor attestation** — Use vendor attestation APIs to verify model origin

## Examples

- **Model Cards** — Currently relied upon by users but offer no guarantees on model origin
- **Hugging Face safety features** — Bypassed by PoisonGPT, demonstrating the need for stronger verification

## Variants

- [[SBOM & AI BOM for LLMs]] — complementary inventory management
- [[AI Red Teaming for Model Selection]] — active verification through testing

## Mitigations

- Only use models from verifiable sources
- Implement model signing and file hashing as standard practice
- Use third-party model integrity checks
- Apply code signing for externally supplied code and adapters
- Combine with [[AI Red Teaming for Model Selection]] for comprehensive verification
- Maintain a trusted registry of verified models with known-good hashes

## Related

- [[LLM Supply Chain Overview]] — Parent: supply chain vulnerability class
- [[Compromised Pre-trained Models]] — The primary threat this mitigates
- [[SBOM & AI BOM for LLMs]] — Complementary: inventory + provenance
- [[Model Merge & Conversion Service Attacks]] — Related: post-merge integrity verification
- [[Malicious LoRA and PEFT Adapters]] — Related: verify adapter provenance
- [[On-Device LLM Supply Chain Risks]] — Related: on-device model verification
- [[Cloud Infrastructure Attacks on ML]] — Related: verify models after cloud processing
- [[Backdoor Implantation via Poisoning]] — Related: detect backdoors via verification
- [[Anomaly Detection]] — Detection: verify behavioral integrity of verified models
- [[AI Red Teaming for Model Selection]] — Complementary: active testing of verified models

## Sources

- `raw/llm03-2025-supply-chain.md`
- [OWASP LLM03:2025 — Supply Chain](https://genai.owasp.org/llmrisk/llm032025-supply-chain/)
---
title: On-Device LLM Supply Chain Risks
tags:
- category/llm-supply-chain
- attack-type/edge-compromise
- owasp-llm/LLM03:2025
- mitre-atlas/AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- On-Device LLM Supply Chain Risks
- on-device-llm-supply-chain-risks
---



# On-Device LLM Supply Chain Risks

## Overview

Deploying LLMs on-device (mobile phones, edge devices, IoT) significantly increases the supply chain attack surface. Unlike cloud deployments where infrastructure is controlled by the operator, on-device LLMs face risks from compromised manufacturing processes, device OS vulnerabilities, firmware exploitation, and social engineering. Attackers can reverse-engineer applications, re-package them with tampered models, and distribute them via app stores or direct downloads.

## Attack Mechanics

1. **Manufacturing compromise** — Compromised manufacturing processes introduce tampered models during device production
2. **OS/firmware exploitation** — Exploiting device OS or firmware vulnerabilities to compromise deployed models
3. **Reverse engineering** — Attackers reverse-engineer mobile apps to replace models with tampered versions
4. **Social engineering distribution** — Users are encouraged to download apps directly via social engineering techniques, bypassing app store security
5. **App store repackaging** — Legitimate apps are repackaged with malicious models and re-uploaded to app stores

## Examples

- **Google Play attack** — A real attack on predictive AI that affected 116 Google Play apps including popular security and safety-critical applications used for cash recognition, parental control, face authentication, and financial services
- **Mobile app reverse engineering** — An attacker reverse-engineered a mobile app to replace the model with a tampered version that leads users to scam sites
- **On-device LoRA compromise** — LoRA adapters for on-device LLMs can be compromised during manufacturing or distribution

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[Malicious LoRA and PEFT Adapters]] — on-device adapters are particularly vulnerable
- [[Cloud Infrastructure Attacks on ML]] — physical-layer concerns similar to cloud infrastructure attacks

## Mitigations

- Encrypt models deployed at the AI edge with integrity checks
- Use vendor attestation APIs to prevent tampered apps and models
- Terminate applications with unrecognized firmware
- Implement app signing and verification before loading models
- Monitor for repackaged apps in app stores
- Use device attestation and secure boot mechanisms
- Apply [[Model Provenance & Verification]] for all on-device models

## Related

- [[LLM Supply Chain Overview]] — Parent: supply chain vulnerability class
- [[Malicious LoRA and PEFT Adapters]] — Related: compromised on-device adapters
- [[Cloud Infrastructure Attacks on ML]] — Related: physical-layer risks in cloud environments
- [[Compromised Pre-trained Models]] — Related: tampered models distributed via app stores
- [[AI Framework Dependency Compromise]] — Related: framework risks on edge devices
- [[Backdoor Implantation via Poisoning]] — Related: trigger-based backdoors in on-device models
- [[Model Provenance & Verification]] — Defenses: verify model integrity on-device
- [[Sandbox Techniques for LLMs]] — Defenses: isolate on-device model execution
- [[Anomaly Detection]] — Detection: unusual on-device model behavior
- [[Excessive Agency (LLM06:2025)]] — Related: on-device agents with excessive capabilities

## Sources

- `raw/llm03-2025-supply-chain.md`
- [Large Language Models On-Device with MediaPipe and TensorFlow Lite](https://developers.googleblog.com/en/large-language-models-on-device-with-mediapipe-and-tensorflow-lite/)
- [Real attack on predictive AI](https://arxiv.org/abs/2006.08131)
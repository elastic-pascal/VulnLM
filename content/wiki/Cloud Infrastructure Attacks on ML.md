---
title: Cloud Infrastructure Attacks on ML
tags:
- category/llm-supply-chain
- attack-type/infrastructure-compromise
- owasp-llm/LLM03:2025
- mitre-atlas/AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm03-2025-supply-chain.md
aliases:
- Cloud Infrastructure Attacks on ML
---


# Cloud Infrastructure Attacks on ML

## Overview

Cloud infrastructure attacks target the underlying hardware, virtualization layers, and shared resources that host ML workloads. These attacks exploit firmware vulnerabilities, memory leakage, and shared resource isolation failures to compromise LLM deployments. The risk is particularly high for ML because models are large, computationally intensive, and often processed in shared GPU environments where isolation failures can lead to data exfiltration or model theft.

## Attack Mechanics

1. **CloudBorne** — Exploiting firmware vulnerabilities in shared cloud environments to compromise physical servers hosting virtual instances
2. **CloudJacking** — Malicious control or misuse of cloud instances, potentially leading to unauthorized access to critical LLM deployment platforms
3. **LeftOvers** — Exploitation of leaked GPU local memory to recover sensitive data from adjacent processes
4. **Shared resource exploitation** — Leveraging shared compute resources and vulnerabilities in virtualization layers

## Examples

- **CloudBorne attack** — Exploits firmware vulnerabilities in shared cloud environments, compromising physical servers hosting virtual instances
- **CloudJacking** — Malicious control of cloud instances, potentially leading to unauthorized access to critical LLM deployment platforms
- **LeftOvers (LeftoverLocals)** — Exploitation of leaked GPU local memory to recover sensitive data in production servers, development workstations, and laptops. An attacker can use this attack to exfiltrate sensitive data from LLM inference processes

## Variants

- [[LLM Supply Chain Overview]] — broader context
- [[AI Framework Dependency Compromise]] — framework vulnerabilities can lead to infrastructure compromise
- [[On-Device LLM Supply Chain Risks]] — similar physical-layer concerns for edge deployments

## Mitigations

- Implement strict isolation between ML workloads
- Use vendor attestation APIs to verify infrastructure integrity
- Monitor for firmware vulnerabilities and apply patches promptly
- Use dedicated instances for sensitive ML workloads where possible
- Apply network segmentation and least-privilege access controls
- Implement [[Model Provenance & Verification]] for models processed in cloud environments

## Related

- [[LLM Supply Chain Overview]] — Parent: supply chain vulnerability class
- [[AI Framework Dependency Compromise]] — Related: framework compromise leads to infrastructure attacks
- [[On-Device LLM Supply Chain Risks]] — Related: physical-layer risks on edge devices
- [[Compromised Pre-trained Models]] — Related: compromised infrastructure steals models
- [[Sensitive Information Disclosure (LLM02:2025)]] — Impact: memory leakage exposes training data
- [[Model Provenance & Verification]] — Defenses: verify infrastructure integrity
- [[Access Controls for LLMs]] — Defenses: least-privilege access to cloud resources
- [[Anomaly Detection]] — Detection: unusual compute patterns or memory access
- [[Sandbox Techniques for LLMs]] — Defenses: isolate ML workloads from shared infrastructure

## Sources

- `raw/llm03-2025-supply-chain.md`
- [LeftoverLocals: Listening to LLM responses through leaked GPU local memory](https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/)
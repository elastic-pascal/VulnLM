---
title: Unbounded Consumption (LLM10:2025)
tags:
- category:resource-exhaustion
- attack-type:denial-of-service
- attack-type:economic
- attack-type:model-extraction
- owasp-llm: LLM10:2025
- mitre-atlas: AML.T0029
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Unbounded Consumption
- unbounded-consumption-llm102025
---



# Unbounded Consumption (LLM10:2025)

## Overview

Unbounded Consumption is a security vulnerability class in which a Large Language Model (LLM) application allows users to conduct excessive and uncontrolled inferences. Unlike traditional DoS attacks, unbounded consumption exploits the inherent computational demands of LLMs — especially in cloud environments — leading to risks such as denial of service (DoS), economic losses, model theft, and service degradation.

The high per-request cost of LLM inference makes applications particularly vulnerable to resource exploitation and unauthorized usage.

## Key Characteristics

- **Resource-intensive**: LLM inference demands significant computational resources (GPU/CPU, memory)
- **Cost-amplifying**: Cloud-based pay-per-use models create financial incentives for abuse
- **Multi-impact**: A single attack vector can simultaneously degrade service, drain wallets, and extract model data
- **Difficult to distinguish**: Legitimate heavy usage can be indistinguishable from malicious consumption

## Attack Categories

Unbounded Consumption encompasses several distinct attack vectors:

1. **Service Disruption** — Overloading the LLM through excessive or inefficient inputs
   - [[Variable-Length Input Flood]]
   - [[Continuous Input Overflow]]
   - [[Resource-Intensive Queries]]

2. **Economic Exploitation** — Exploiting pay-per-use pricing models
   - [[Denial of Wallet (DoW)]]

3. **Model Extraction & Theft** — Harvesting model weights or creating functional replicas
   - [[Model Extraction via API]]
   - [[Functional Model Replication]]
   - [[Side-Channel Attacks on LLMs]]

## Related Concepts

- Related to [[Denial of Service in LLMs]] attacks in traditional web applications, but amplified by the compute costs of LLMs
- Overlaps with [[Model Inversion Attacks]] when the goal is to extract model information
- Connected to [[Improper Output Handling]] when resource-intensive outputs trigger cascading failures

## Impact

- **Denial of Service**: System becomes unresponsive to legitimate users
- **Economic Loss**: Unsustainable costs to the service provider via pay-per-use models
- **Intellectual Property Theft**: Partial or full model replication via extraction
- **Service Degradation**: Reduced quality of service even if not fully disrupted

## Related

- [[Unbounded Consumption Mitigations]]
- [[Denial of Wallet (DoW)]]
- [[Model Extraction via API]]
- [[Model Inversion Attacks]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`
- OWASP GenAI — LLM10:2025 Unbounded Consumption
- MITRE ATLAS: AML.T0029 (Denial of ML Service), AML.T0034 (Cost Harvesting)
- MITRE CWE-400: Uncontrolled Resource Consumption

---
title: Side-Channel Attacks on LLMs
tags:
- category:model-theft
- attack-type:side-channel
- attack-type:information-extraction
- owasp-llm: LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- side-channel-attacks-on-llms
---


# Side-Channel Attacks on LLMs

## Overview

Side-Channel Attacks on LLMs exploit input filtering techniques and system behaviors to harvest model weights and architectural information. These attacks bypass intended protections by exploiting unintended information leaks through the system's responses, timing, or error messages.

## Attack Mechanics

1. **Filter Bypass**: The attacker identifies and bypasses input filtering mechanisms
2. **Information Harvesting**: The attacker exploits side channels to extract model information
3. **Reconstruction**: Collected information is used to reconstruct model architecture or weights
4. **Exploitation**: The extracted information enables targeted attacks or model replication

## Technical Details

- **Timing Side Channels**: Variations in response time reveal information about model processing
- **Error Message Leakage**: Detailed error messages may reveal model architecture or internal state
- **Memory Access Patterns**: Observing resource usage patterns can infer model structure
- **Filter Evasion**: Bypassing input filtering to perform side-channel attacks on the model's remote-controlled resources

## Attack Scenarios

- A malicious attacker bypasses input filtering techniques and preambles of the LLM to perform a side-channel attack and retrieve model information to a remote-controlled resource under their control.

## Impact

- **Model Architecture Exposure**: Revealing model structure aids targeted attacks
- **Weight Extraction**: Partial or full recovery of model weights enables replication
- **Security Bypass**: Knowledge of internal mechanics enables more effective attacks
- **Intellectual Property Theft**: Proprietary model details are leaked

## Mitigations

- Implement [[Sandbox Techniques for LLMs]] to restrict the LLM's access to network resources and internal services
- Apply strict input validation to prevent filter bypass
- Use [[Access Controls for LLMs]] to detect side-channel attempts
- Implement [[Access Controls for LLMs]] with role-based access control (RBAC)
- Use a centralized ML model inventory for governance

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Model Extraction via API]]
- [[Functional Model Replication]]
- [[Model Inversion Attacks]]
- [[System Prompt Leakage (LLM07:2025)]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`
- "I Know What You See" (arXiv:1803.05847) — Side-channel attack research

---
title: Variable-Length Input Flood
tags:
- category:resource-exhaustion
- attack-type:denial-of-service
- attack-type:input-flood
- owasp-llm: LLM10:2025
- mitre-atlas: AML.T0029
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Variable Length Input Flood
- Variable-Length Input Flood
- variable-length-input-flood
---



# Variable-Length Input Flood

## Overview

A Variable-Length Input Flood is an attack technique where attackers overload an LLM with numerous inputs of varying lengths, exploiting processing inefficiencies in how the model handles different input sizes. This can deplete resources and potentially render the system unresponsive, significantly impacting service availability.

## Attack Mechanics

1. **Preparation**: The attacker identifies the target LLM application and its API endpoint
2. **Exploitation**: The attacker sends a high volume of requests with inputs of varying lengths
3. **Amplification**: Different input lengths trigger different computational pathways, maximizing resource consumption
4. **Impact**: The combination of high request volume and variable processing loads overwhelms the system

The attack is particularly effective because:
- LLMs have non-linear compute costs relative to input length
- Processing inefficiencies at certain input sizes can be exploited
- The variable nature of inputs makes detection more difficult than uniform flooding

## Variants

- **Sequential Flooding**: Sending inputs one after another from a single source
- **Distributed Flooding**: Coordinating multiple sources to flood the system
- **Targeted Length Flooding**: Exploiting known inefficient input length ranges

## Examples

- An attacker submits an unusually large input to an LLM application that processes text data, resulting in excessive memory usage and CPU load, potentially crashing the system or significantly slowing down the service.

## Mitigations

- Implement strict input validation and size limits (see [[Unbounded Consumption Mitigations]])
- Apply [[Rate Limiting for LLMs]] to restrict the number of requests per source
- Set timeouts for resource-intensive operations
- Use [[Graceful Degradation in LLM Services]] to maintain partial functionality under load

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Denial of Wallet (DoW)]]
- [[Resource-Intensive Queries]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

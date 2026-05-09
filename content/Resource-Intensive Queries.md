---
title: Resource-Intensive Queries
tags:
- category:resource-exhaustion
- attack-type:denial-of-service
- attack-type:compute-exploitation
- owasp-llm: LLM10:2025
- mitre-atlas: AML.T0029
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Resource Intensive Queries
- Resource-Intensive Queries
- resource-intensive-queries
---



# Resource-Intensive Queries

## Overview

Resource-Intensive Queries are attacks where the attacker submits unusually demanding queries involving complex sequences or intricate language patterns. These queries drain system resources, leading to prolonged processing times and potential system failures.

## Attack Mechanics

1. **Query Crafting**: The attacker designs queries that trigger the most computationally expensive processing paths
2. **Submission**: The crafted queries are sent to the LLM API
3. **Resource Drain**: Each query consumes disproportionate resources relative to the value of the output
4. **Impact**: Prolonged processing times lead to resource exhaustion and potential system failure

## Technical Details

- **Complex Sequences**: Queries with nested logic, multi-step reasoning, or extensive chain-of-thought requirements
- **Intricate Language Patterns**: Adversarial inputs designed to trigger maximum computational effort
- **Output Generation**: Requests for extremely long outputs (e.g., "write a 1000-page essay")
- **Token Generation**: Queries designed to maximize output token count, which is often more expensive than input tokens

## Attack Patterns

- **Sponge Attack**: Submitting queries that "soak up" resources through repeated or recursive processing
- **Energy-Latency Attacks**: Exploiting the trade-off between computational energy and response time
- **Recursive Reasoning**: Queries that trigger the model to reason about itself or recurse deeply

## Examples

- Scenario: An attacker crafts specific inputs designed to trigger the LLM's most computationally expensive processes, leading to prolonged CPU usage and potential system failure.

## Mitigations

- Set timeouts for query processing
- Implement [[Rate Limiting for LLMs]] based on query complexity, not just volume
- Apply [[Resource Allocation Management for LLMs]] to cap per-request resource consumption
- Use [[Glitch Token Filtering]] to detect known adversarial patterns
- Implement [[Graceful Degradation in LLM Services]] under heavy load

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Variable-Length Input Flood]]
- [[Denial of Wallet (DoW)]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

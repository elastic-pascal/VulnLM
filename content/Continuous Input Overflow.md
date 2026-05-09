---
title: Continuous Input Overflow
tags:
- category:resource-exhaustion
- attack-type:denial-of-service
- attack-type:context-window-abuse
- owasp-llm: LLM10:2025
- mitre-atlas: AML.T0029
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Continuous Input Overflow
---


# Continuous Input Overflow

## Overview

Continuous Input Overflow is an attack technique where attackers continuously send inputs that exceed the LLM's context window. This leads to excessive computational resource use, resulting in service degradation and operational disruptions.

## Attack Mechanics

1. **Context Window Identification**: The attacker determines the maximum context window size of the target LLM
2. **Overflow Creation**: The attacker sends inputs designed to exceed this limit
3. **Resource Amplification**: Each overflow event triggers expensive computation as the system attempts to handle oversized contexts
4. **Persistence**: The attack continues over time, maintaining sustained pressure on resources

## Technical Details

- **Context Window Abuse**: Most LLMs have a finite context window (e.g., 4K, 8K, 128K tokens). Inputs exceeding this limit may trigger fallback behaviors that are computationally expensive
- **Truncation Exploitation**: When inputs are truncated, the attacker may repeatedly resend modified versions to maintain processing pressure
- **Memory Accumulation**: Some implementations may buffer oversized inputs before rejecting them, creating memory pressure

## Examples

- An attacker continuously submits inputs that exceed the context window of an LLM application, causing the system to repeatedly attempt processing, allocating resources, and failing — creating a denial-of-service condition.

## Variants

- **Context Window Probing**: Gradually increasing input size to discover the exact limit and exploit boundary conditions
- **Repeated Overflow**: Sending the same oversized input repeatedly to maintain pressure
- **Multi-Segment Overflow**: Sending multiple partial inputs that individually appear valid but combine to overflow

## Mitigations

- Implement strict input size validation before processing
- Set timeouts for resource-intensive operations
- Apply [[Rate Limiting for LLMs]] to prevent sustained overflow attacks
- Use [[Graceful Degradation in LLM Services]] to handle overflow without cascading failures

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Variable-Length Input Flood]]
- [[Resource-Intensive Queries]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

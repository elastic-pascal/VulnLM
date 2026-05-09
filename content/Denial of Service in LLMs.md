---
title: Denial of Service in LLMs
tags:
- category:llm-attack
- attack-type:denial-of-service
- owasp-llm:LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Denial of Service in LLMs
---


# Denial of Service in LLMs

## Overview

Denial of Service (DoS) in the context of LLMs refers to attacks that disrupt the availability of LLM services, either by overwhelming system resources or by exploiting vulnerabilities to cause service degradation or interruption. Unlike [[Unbounded Consumption (LLM10:2025)]] which focuses on financial exploitation, DoS attacks specifically target service availability.

## Attack Types

### Resource Exhaustion
- Flooding the model with excessively long inputs to exhaust memory
- Launching queries requiring excessive computation (e.g., extremely long reasoning chains)
- Causing context window overflow through repetitive inputs

### Inference Bottleneck Attacks
- Sending many concurrent requests to overwhelm inference capacity
- Triggering expensive model operations through carefully crafted inputs
- Exploiting model architecture weaknesses (e.g., attention mechanism bottlenecks)

### API Rate Exhaustion
- Exhausting API quotas or billing limits for legitimate users
- Triggering automatic service suspension through abuse detection systems
- Causing cascading failures in service meshes

## Relationship to Unbounded Consumption

[[Denial of Wallet (DoW)]] is a variant specifically targeting pay-per-token models, while traditional [[Denial of Service in LLMs]] targets service availability. Both fall under the broader [[Unbounded Consumption (LLM10:2025)]] attack category.

## Defenses

- [[Rate Limiting for LLMs]] for LLMs — Control request and token throughput
- [[Graceful Degradation in LLM Services]] — Maintain core functionality under load
- [[Resource Allocation Management for LLMs]] — Isolate and limit resource usage per user
- [[Timeouts and Throttling for LLMs]] — Limit processing time per request

## Related Vulnerabilities

- [[Unbounded Consumption (LLM10:2025)]] — Financial exploitation variant
- [[Continuous Input Overflow]] — Specific resource exhaustion technique
- [[Resource-Intensive Queries]] — Computation-based DoS

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

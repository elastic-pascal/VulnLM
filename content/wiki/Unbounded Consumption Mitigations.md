---
title: Unbounded Consumption Mitigations
tags:
- category/mitigation
- attack-type/defense
- owasp-llm/LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Unbounded Consumption Mitigations
- unbounded-consumption-mitigations
---



# Unbounded Consumption Mitigations

## Overview

Unbounded consumption mitigations encompass techniques and controls designed to prevent or limit attacks that exploit unlimited resource consumption in LLM APIs and services. These mitigations address both financial attacks (like [[Denial of Wallet (DoW)]]) and availability attacks (like [[Denial of Service in LLMs]]).

## Core Mitigation Strategies

### Rate Limiting
- Implement [[Rate Limiting for LLMs]] for LLMs to control request and token throughput
- Apply limits per user, per application, and per IP address
- Use adaptive rate limiting that responds to usage patterns

### Quota Management
- Set and enforce consumption quotas across time periods
- Implement hard limits that trigger service suspension when exceeded
- Provide graduated responses: warnings, throttling, and suspension

### Input Controls
- Apply [[Glitch Token Filtering]] to detect and reject anomalous inputs
- Implement [[Timeouts and Throttling for LLMs]] to limit processing duration
- Use [[Input Validation for LLMs]] to filter malicious or exploitative content

### Resource Management
- Deploy [[Resource Allocation Management for LLMs]] to isolate and limit resource usage
- Implement [[Graceful Degradation in LLM Services]] to maintain core functionality under load
- Use [[Sandbox Techniques for LLMs]] to contain model execution

### Monitoring and Detection
- Track consumption patterns for anomaly detection
- Implement logging for all API usage and model interactions
- Deploy real-time alerts for suspicious consumption patterns

## Defense in Depth

Effective mitigation requires multiple overlapping controls:

1. **Preventive**: Input validation, rate limiting, quota enforcement
2. **Detective**: Anomaly detection, usage monitoring, alerting
3. **Corrective**: Auto-scaling, service degradation, incident response

## Related Concepts

- [[Unbounded Consumption (LLM10:2025)]] — The vulnerability class these mitigations address
- [[Model Extraction via API]] — Resource-intensive extraction attempts
- [[Functional Model Replication]] — Replication attempts that consume resources
- [[Side-Channel Attacks on LLMs]] — Inferring information through resource usage patterns

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

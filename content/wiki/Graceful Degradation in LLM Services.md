---
title: Graceful Degradation in LLM Services
tags:
- category/mitigation
- attack-type/defense
- owasp-llm/LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Graceful Degradation
- Graceful Degradation in LLM Services
---


# Graceful Degradation in LLM Services

## Overview

Graceful degradation in LLM services refers to the ability of a system to maintain core functionality under high load, resource constraints, or partial failure conditions. Rather than completely failing when under attack or stress, the system degrades its capabilities in a controlled manner to preserve availability.

## Degradation Strategies

### Quality Degradation
- Switch to smaller/faster models under load
- Reduce response quality to maintain throughput
- Implement tiered service levels based on resource availability

### Feature Degradation
- Disable expensive features (e.g., long context, reasoning) under load
- Fall back to simpler processing modes
- Maintain core chat functionality while disabling advanced features

### Rate Degradation
- Reduce token generation rates during high demand
- Implement request queuing with priority levels
- Apply progressive throttling before hard limits

## Defense Applications

### Against Resource Exhaustion
- Maintain basic functionality during [[Continuous Input Overflow]] attacks
- Keep critical services available during [[Resource-Intensive Queries]]
- Prevent complete service outage from [[Denial of Service in LLMs]]

### Against Model Extraction
- Degraded quality output can include noise to resist [[Model Extraction via API]]
- Reduced precision hinders [[Functional Model Replication]]
- Quality degradation makes [[Model Inversion Attacks]] less effective

## Implementation Patterns

### Fallback Models
- Maintain backup models for different load conditions
- Switch between small, medium, and large models based on demand
- Implement model chaining for different request complexity levels

### Caching and Shortcuts
- Cache frequent queries to reduce compute load
- Use simplified processing for low-risk requests
- Implement heuristic shortcuts for common patterns

### Circuit Breakers
- Detect failing subsystems and redirect traffic
- Prevent cascade failures across components
- Implement automatic recovery when conditions improve

## Monitoring and Recovery

### Health Checks
- Monitor system performance metrics continuously
- Detect degradation before users experience impact
- Implement automated alerting for abnormal conditions

### Recovery Procedures
- Define clear recovery steps for different degradation states
- Implement automatic scaling to restore full capacity
- Maintain operational runbooks for manual intervention

## Related Controls

- [[Timeouts and Throttling for LLMs]] — Control processing duration alongside degradation
- [[Rate Limiting for LLMs]] — Complement degradation with throughput controls
- [[Resource Allocation Management for LLMs]] — Manage resources during degraded operation

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

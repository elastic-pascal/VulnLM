---
title: Timeouts and Throttling for LLMs
tags:
- category/mitigation
- attack-type/defense
- owasp-llm/LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Timeouts and Throttling
- Timeouts and Throttling for LLMs
- timeouts-and-throttling-for-llms
---



# Timeouts and Throttling for LLMs

## Overview

Timeouts and throttling for LLMs involves controlling the duration and speed of model processing to prevent resource exhaustion attacks and ensure fair service delivery. These controls limit how long a request can process and control the rate of processing across all users.

## Timeouts

### Request Timeouts
- Set maximum processing time per API request
- Terminate long-running inference operations
- Prevent resource monopolization by single requests

### Generation Timeouts
- Limit the time spent generating completions
- Implement token-per-second limits for output generation
- Prevent extended reasoning chains from consuming resources

### Connection Timeouts
- Set idle connection timeout limits
- Close inactive sessions to free resources
- Implement keep-alive timeout policies

## Throttling

### Processing Throttling
- Slow down processing during high load periods
- Implement fair queuing for concurrent requests
- Apply priority-based throttling for enterprise users

### Output Throttling
- Limit token generation rate per second
- Control the speed of streaming responses
- Prevent rapid-fire request patterns

### Adaptive Throttling
- Adjust throttle levels based on system load
- Implement machine learning for demand prediction
- Apply differential throttling for suspicious patterns

## Defense Applications

### Resource Exhaustion Prevention
- Mitigate [[Continuous Input Overflow]] through request timeouts
- Limit impact of [[Resource-Intensive Queries]] via processing caps
- Throttle suspicious rapid-request patterns

### Cost Control
- Prevent [[Denial of Wallet (DoW)]] attacks through processing limits
- Implement token generation rate controls
- Apply budget-aware throttling for prepaid systems

## Implementation Considerations

### Timeout Configuration
- Balance between user experience and security
- Consider model complexity when setting limits
- Implement graceful error responses for timed-out requests

### Throttle Calibration
- Set thresholds based on normal usage patterns
- Implement gradual rather than sudden throttle increases
- Provide users visibility into throttle status

### Error Handling
- Return appropriate HTTP status codes (429 Too Many Requests)
- Include retry-after headers for throttled requests
- Implement exponential backoff for client retry logic

## Related Controls

- [[Rate Limiting for LLMs]] for LLMs — Complement timing controls with throughput limits
- [[Resource Allocation Management for LLMs]] — Control resources alongside timing controls
- [[Graceful Degradation in LLM Services]] — Maintain functionality under throttling

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

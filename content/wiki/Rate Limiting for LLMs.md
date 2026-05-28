---
title: Rate Limiting for LLMs
tags:
- category/mitigation
- attack-type/defense
- owasp-llm/LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Rate Limiting
- Rate Limiting for LLMs
- rate-limiting-for-llms
---



# Rate Limiting for LLMs

## Overview

Rate limiting is a critical mitigation technique for unbounded consumption attacks and resource exhaustion vulnerabilities in LLM applications. It involves restricting the number of requests, tokens, or API calls that a user, application, or IP address can make within a specified time period.

## Attack Context

Rate limiting primarily defends against:

- [[Unbounded Consumption (LLM10:2025)]] — Prevents attackers from exhausting billing through excessive usage
- [[Continuous Input Overflow]] — Limits the rate of token consumption from continuous input flooding
- [[Variable-Length Input Flood]] — Mitigates variable-length inputs designed to bypass rate limits
- [[Denial of Wallet (DoW)]] — Reduces financial impact by capping token consumption per time period
- [[Resource-Intensive Queries]] — Prevents single users from monopolizing compute resources

## Implementation Strategies

### Token-Based Rate Limiting
- Limit the total number of tokens (input + output) per user per time period
- Example: 10,000 tokens per minute per user

### Request-Based Rate Limiting
- Limit the number of API calls or requests per time period
- Example: 100 requests per minute per IP address

### Adaptive Rate Limiting
- Dynamically adjust limits based on system load, user behavior, and anomaly detection
- Implement slower rates for suspicious patterns (e.g., rapidly increasing token usage)

### Multi-Layer Rate Limiting
- Apply limits at multiple layers: API gateway, application layer, model inference
- Combines IP-based, user-based, and model-based rate limiting

## Limitations

- **Tokenization differences**: Users can exploit differences in tokenization to increase token count while keeping character count low
- **Quota management**: Rate limits alone are insufficient without proper quota tracking and billing controls
- **Evasion techniques**: Attackers may distribute requests across multiple accounts, IPs, or API keys

## Related Mitigations

- [[Quota Management for LLMs]] — Track cumulative usage alongside rate limits
- [[Input Validation for LLMs]] — Validate inputs before processing
- [[Timeouts and Throttling for LLMs]] — Control processing duration
- [[Anomaly Detection]] — Detect and respond to unusual usage patterns

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

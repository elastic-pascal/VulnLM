---
title: Glitch Token Filtering
tags:
- category:mitigation
- attack-type:defense
- owasp-llm:LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Glitch Token Filtering
---


# Glitch Token Filtering

## Overview

Glitch token filtering is a mitigation technique that identifies and filters out unusual, anomalous, or adversarial tokens that may be used to exploit LLM systems or trigger resource-intensive processing. This technique focuses on the input processing layer to prevent exploitation before it impacts system resources.

## Attack Context

Glitch tokens are exploited in:

- [[Unbounded Consumption (LLM10:2025)]] — Anomalous tokens can inflate token counts without increasing character length
- [[Resource-Intensive Queries]] — Special tokens may trigger expensive model operations
- [[Continuous Input Overflow]] — Token flooding using rare or glitch tokens

## Detection Approaches

### Vocabulary Filtering
- Maintain a whitelist of expected tokens
- Flag or reject tokens outside normal distribution
- Monitor for unusual token frequency patterns

### Frequency Analysis
- Track token usage patterns across sessions
- Detect sudden spikes in rare token usage
- Identify token sequences that correlate with resource exhaustion

### Heuristic Detection
- Identify tokens that appear in adversarial prompt libraries
- Detect tokens used in known exploitation techniques
- Flag unusual character sequences that may encode malicious payloads

## Implementation Considerations

### False Positives
- Legitimate technical or domain-specific terminology may trigger filters
- Balance security with usability to avoid blocking legitimate queries
- Implement allowlists for trusted users and applications

### Tokenization Compatibility
- Filters must be compatible with the model's tokenizer
- Consider multi-lingual models with diverse token sets
- Account for subword tokenization that may split legitimate words

## Related Mitigations

- [[Rate Limiting for LLMs]] for LLMs — Complement filtering with throughput controls
- [[Input Validation for LLMs]] — Apply at multiple layers of the processing pipeline
- [[Anomaly Detection]] — Use machine learning for adaptive filtering
- [[Timeouts and Throttling for LLMs]] — Limit impact of tokens that bypass filters

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

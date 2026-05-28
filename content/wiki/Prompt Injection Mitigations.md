---
title: Prompt Injection Mitigations
tags:
- category/mitigation
- mitigation-type:defensive-design
- owasp-llm/llm-01
created: 2026-04-15
updated: 2026-04-15
sources:
- raw/llm01-2025-prompt-injection.md
aliases:
- Prompt Injection Mitigations
- prompt-injection-mitigations
---



# Prompt Injection Mitigations

## Overview

Prompt injection vulnerabilities are inherent to the nature of generative AI. Given the stochastic influence at the heart of the way models work, it is **unclear if there are fool-proof methods of prevention** [1]. However, the following measures can significantly mitigate the impact of prompt injections.

## Mitigation Strategies

### 1. Constrain Model Behavior

Provide specific instructions about the model's role, capabilities, and limitations within the system prompt. Enforce strict context adherence, limit responses to specific tasks or topics, and instruct the model to ignore attempts to modify core instructions [1].

### 2. Define and Validate Expected Output Formats

Specify clear output formats, request detailed reasoning and source citations, and use deterministic code to validate adherence to these formats [1].

### 3. Implement Input and Output Filtering

Define sensitive categories and construct rules for identifying and handling such content. Apply semantic filters and use string-checking to scan for non-allowed content. Evaluate responses using the **RAG Triad**: Assess context relevance, groundedness, and question/answer relevance to identify potentially malicious outputs [1].

### 4. Enforce Privilege Control and Least Privilege Access

Provide the application with its own API tokens for extensible functionality, and handle these functions in code rather than providing them to the model. Restrict the model's access privileges to the minimum necessary for its intended operations [1].

### 5. Require Human Approval for High-Risk Actions

Implement human-in-the-loop controls for privileged operations to prevent unauthorized actions [1].

### 6. Segregate and Identify External Content

Separate and clearly denote untrusted content to limit its influence on user prompts [1].

### 7. Conduct Adversarial Testing and Attack Simulations

Perform regular penetration testing and breach simulations, treating the model as an untrusted user to test the effectiveness of trust boundaries and access controls [1].

## Key Principles

- **Defense in depth**: No single mitigation is sufficient; layer multiple controls
- **Principle of least privilege**: Minimize the model's access and capabilities
- **Human oversight**: Keep humans in the loop for critical decisions
- **Continuous testing**: Regularly test defenses against evolving attack techniques

## Related

- [[Prompt Injection]] — The attack this mitigates
- [[Direct Prompt Injection]] — Variant: user-controlled input injection
- [[Indirect Prompt Injection]] — Variant: external data injection
- [[Multimodal Prompt Injection]] — Variant: injection across modalities
- [[Payload Splitting]] — Variant: fragmented injection payloads
- [[Jailbreaking]] — Related: deliberate override of model constraints
- [[System Prompt Leakage Mitigations]] — Complementary: prevent system prompt exposure
- [[Input Validation for LLMs]] — Complementary: input-level validation
- [[Anomaly Detection]] — Complementary: behavioral monitoring for injection patterns
- [[Excessive Agency Mitigations]] — Complementary: limit agent capabilities post-injection
- [[Glitch Token Filtering]] — Complementary: detect adversarial token patterns
- [[Source-Sink Analysis]] — Complementary: constrain attack sinks

## Sources

- `raw/llm01-2025-prompt-injection.md` (OWASP LLM01:2025)

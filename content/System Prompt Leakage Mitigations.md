---
title: System Prompt Leakage Mitigations
tags:
- category:defense
- defense-type:prompt-security
- owasp-llm: LLM07
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm07-2025-system-prompt-leakage.md
aliases:
- System Prompt Leakage Mitigations
- system-prompt-leakage-mitigations
---



# System Prompt Leakage Mitigations

## Overview

Mitigating system prompt leakage requires a fundamental shift: **security controls should not reside in the LLM's system prompt**. Instead, implement defenses in deterministic, auditable systems outside the model.

## Mitigation Strategies

### 1. Separate Sensitive Data from System Prompts

**Principle**: Never embed sensitive information directly in system prompts.

**Actions**:
- Remove API keys, auth keys, database names, user roles, and permission structures from system prompts
- Externalize sensitive information to systems the model does not directly access
- Use environment variables, secret managers, or dedicated configuration stores
- Apply [[Sensitive Data Sanitization]] to all prompts before sending to the LLM

### 2. Avoid Reliance on System Prompts for Strict Behavior Control

**Principle**: System prompts cannot be trusted as security controls.

**Rationale**: LLMs are susceptible to [[Prompt Injection]] attacks that can alter or bypass system prompt instructions.

**Actions**:
- Do not use system prompts to enforce security-critical behavior
- Rely on external systems for behavior control
- Example: Detecting and preventing harmful content should be done in external systems, not via system prompt instructions
- Use system prompts for guidance and style, not for security enforcement

### 3. Implement Guardrails Outside the LLM

**Principle**: An independent system should validate LLM outputs, not rely on the LLM to self-police.

**Actions**:
- Implement an output inspection system that determines if the model is in compliance with expectations
- Train particular behavior into the model (e.g., not revealing its system prompt), but **do not rely on this as a guarantee**
- Use automated content scanning and validation
- Consider output filtering as documented in [[Prompt Injection Mitigations]]

### 4. Ensure Security Controls Are Enforced Independently

**Principle**: Critical security controls must occur in deterministic, auditable systems — not in the LLM.

**Actions**:
- **Privilege separation**: Do not delegate authorization to the LLM through system prompts
- **Authorization bounds checks**: Enforce access controls in the application layer, not the LLM layer
- **External validation**: Validate all LLM outputs against security policies before execution
- **Least-privilege agents**: If agents perform tasks requiring different access levels, use multiple agents, each configured with the minimum privileges needed
- See [[Excessive Agency Mitigations]] for detailed guidance on agent privilege management

## Summary

| Mitigation | Key Action | Related Page |
|---|---|---|
| Separate Sensitive Data | Remove secrets from prompts | [[Sensitive Data Sanitization]] |
| Avoid Prompt-Based Controls | Don't trust the LLM for security | [[Prompt Injection Mitigations]] |
| Implement Guardrails | Validate outputs externally | [[Prompt Injection Mitigations]] |
| Enforce Controls Independently | Use deterministic external systems | [[Access Controls for LLMs]] |

## Related

- [[System Prompt Leakage (LLM07:2025)]] — vulnerability overview
- [[Prompt Injection Mitigations]] — input/output defenses
- [[Access Controls for LLMs]] — proper authorization implementation
- [[Excessive Agency Mitigations]] — limiting LLM capabilities

## Sources

- `raw/llm07-2025-system-prompt-leakage.md`
- OWASP GenAI — [LLM07:2025 System Prompt Leakage](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)

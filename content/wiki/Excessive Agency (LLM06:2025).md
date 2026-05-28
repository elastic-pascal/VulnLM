---
title: Excessive Agency (LLM06:2025)
tags:
- category/llm-attack
- attack-type/excessive-agency
- owasp-llm/llm06-2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm06-2025-excessive-agency.md
aliases:
- Excessive Agency
---


# Excessive Agency (LLM06:2025)

## Overview

Excessive Agency is a vulnerability class where an LLM-based system is granted excessive ability to call functions or interface with other systems via extensions (tools, skills, or plugins), enabling damaging actions in response to unexpected, ambiguous, or manipulated outputs from the LLM.

The decision over which extension to invoke may be delegated to an LLM "agent" that dynamically determines actions based on input prompts or LLM output. Agent-based systems typically make repeated calls to an LLM, using output from previous invocations to ground and direct subsequent invocations.

## Key Characteristics

Excessive Agency enables damaging actions regardless of what causes the LLM to malfunction. Common triggers include:

- **[[Hallucination]]/confabulation** — caused by poorly-engineered benign prompts or a poorly-performing model; see [[Misinformation (LLM09:2025)]] for details
- **Direct or indirect prompt injection** — from a malicious user, a compromised extension, or a malicious peer agent in multi-agent systems

## Root Causes

The root cause of Excessive Agency is typically one or more of the following:

1. **[[Excessive Functionality]]** — The agent has access to functions not needed for its intended operation
2. **[[Excessive Permissions]]** — Extensions have permissions on downstream systems beyond what's required
3. **[[Excessive Autonomy]]** — The agent can perform high-impact actions without independent verification

## Relationship to Other Vulnerabilities

**Excessive Agency differs from [[Improper Output Handling]]** (LLM05:2025), which is concerned with insufficient scrutiny of LLM outputs before they are passed to downstream systems. Excessive Agency is about the agent having too much capability, permission, or independence to cause harm even if the output handling itself is technically correct.

## Impact

Excessive Agency can lead to a broad range of impacts across the confidentiality, integrity, and availability spectrum. The specific impact depends on which systems the LLM-based application is able to interact with.

## Example Scenario

See the [[Excessive Agency Case Study — Mailbox Data Exfiltration]] for a detailed example involving a personal assistant application vulnerable to data exfiltration through an indirect prompt injection attack on its mail-reading extension.

## References

- OWASP GenAI Top 10 — [LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)

## Related

- [[Excessive Functionality]]
- [[Excessive Permissions]]
- [[Excessive Autonomy]]
- [[Excessive Agency Mitigations]]
- [[Improper Output Handling]]

## Sources

- `raw/llm06-2025-excessive-agency.md`

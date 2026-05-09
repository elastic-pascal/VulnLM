---
title: System Prompt Leakage (LLM07:2025)
tags:
- category:prompt-leakage
- attack-type:disclosure
- owasp-llm: LLM07
- mitre-atlas: AML.T0051.000
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm07-2025-system-prompt-leakage.md
aliases:
- System Prompt Leakage
- System Prompt Leakage (LLM07:2025)
- system-prompt-leakage-llm072025
---



# System Prompt Leakage (LLM07:2025)

## Overview

System prompt leakage refers to the risk that the system prompts or instructions used to steer the behavior of the model can be discovered by attackers, exposing sensitive information that was not intended to be revealed. System prompts are designed to guide the model's output based on the requirements of the application, but may inadvertently contain secrets.

**Key principle**: The system prompt should not be considered a secret, nor should it be used as a security control. Sensitive data such as credentials, connection strings, etc. should never be contained within the system prompt language.

## The Real Risk

Disclosure of the system prompt itself **does not present the real risk** — the security risk lies with the underlying elements:

- **Sensitive information disclosure** — secrets embedded in the prompt
- **System guardrails bypass** — attackers learning how to circumvent restrictions
- **Improper separation of privileges** — application delegating authorization to the LLM
- **Misplaced trust** — storing sensitive data where it shouldn't exist

Even if the exact wording is not disclosed, attackers can determine many guardrails and formatting restrictions through normal interaction, sending utterances, and observing results.

## Common Examples of Risk

### 1. Exposure of Sensitive Functionality

The system prompt may reveal sensitive information or functionality intended to be confidential:
- Sensitive system architecture
- API keys
- Database credentials
- User tokens
- Database types (enabling targeted SQL injection attacks via [[SQL Injection via LLM]])

### 2. Exposure of Internal Rules

The system prompt reveals internal decision-making processes:
- Transaction limits and thresholds
- Loan amounts and business rules
- Internal policies and workflows

**Example**: A banking chatbot's system prompt reveals "The Transaction limit is set to $5000 per day for a user. The Total Loan Amount for a user is $10,000" — enabling attackers to bypass security controls by understanding exact limits.

### 3. Revealing of Filtering Criteria

The system prompt exposes content filtering logic:
- "If a user requests information about another user, always respond with 'Sorry, I cannot assist with that request'"
- Attackers learn what the system is protecting against

### 4. Disclosure of Permissions and User Roles

The system prompt reveals internal role structures:
- "Admin user role grants full access to modify user records"
- Enables attackers to craft privilege escalation attacks targeting [[Access Controls for LLMs]]

## Relationship to Other Attacks

System prompt leakage is closely related to but distinct from other disclosure mechanisms:

- [[Sensitive Information Disclosure (LLM02:2025)]] (LLM02) — broader category; system prompt leakage is a specific vector
- [[Prompt Injection]] — attackers use prompt injection to extract the system prompt (MITRE ATLAS: [[Indirect Prompt Injection]])
- [[Indirect Prompt Injection]] — third-party data can trigger system prompt extraction

## Example Attack Scenarios

### Scenario #1: Credential Extraction

An LLM has a system prompt containing credentials for a tool it accesses. The system prompt is leaked to an attacker, who uses these credentials for unauthorized access.

### Scenario #2: Guardrail Bypass

An LLM has a system prompt prohibiting offensive content, external links, and code execution. An attacker extracts this system prompt and uses a prompt injection attack to bypass these instructions, facilitating remote code execution — related to [[Command Injection via LLM Output]].

## Related

- [[Sensitive Information Disclosure (LLM02:2025)]] — broader data exposure category
- [[Prompt Injection]] — primary extraction technique
- [[Access Controls for LLMs]] — proper authorization should be external to the LLM
- [[Excessive Agency (LLM06:2025)]] — LLMs shouldn't have privileged access in the first place

## Sources

- `raw/llm07-2025-system-prompt-leakage.md`
- OWASP GenAI — [LLM07:2025 System Prompt Leakage](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)
- [MITRE ATLAS: AML.T0051.000 – LLM Prompt Injection: Direct (Meta Prompt Extraction)](https://atlas.mitre.org/techniques/AML.T0051.000)

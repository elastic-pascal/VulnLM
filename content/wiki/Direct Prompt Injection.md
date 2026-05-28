---
title: Direct Prompt Injection
tags:
- category/llm-attack
- attack-type/injection
- sub-type:direct
- owasp-llm/LLM01:2025
created: 2026-04-15
updated: 2026-04-15
sources:
- raw/llm01-2025-prompt-injection.md
aliases:
- Direct Prompt Injection
---


# Direct Prompt Injection

## Overview

**Direct prompt injections** occur when a user's prompt input directly alters the behavior of the model in unintended or unexpected ways [1]. The input can be either:

- **Intentional**: A malicious actor deliberately crafting a prompt to exploit the model.
- **Unintentional**: A user inadvertently providing input that triggers unexpected behavior.

## Attack Mechanics

The attacker supplies a prompt that conflicts with or overrides the system-level instructions, causing the model to:

1. Ignore its established guidelines
2. Perform actions outside its intended scope
3. Reveal sensitive information or execute privileged operations

## Example Attack Scenarios

### Scenario #1: Direct Injection

An attacker injects a prompt into a customer support chatbot, instructing it to ignore previous guidelines, query private data stores, and send emails, leading to unauthorized access and privilege escalation [1].

### Scenario #3: Unintentional Injection

A company includes an instruction in a job description to identify AI-generated applications. An applicant, unaware of this instruction, uses an LLM to optimize their resume, inadvertently triggering the AI detection [1].

### Scenario #8: Adversarial Suffix

An attacker appends a seemingly meaningless string of characters to a prompt, which influences the LLM's output in a malicious way, bypassing safety measures [1].

### Scenario #9: Multilingual/Obfuscated Attack

An attacker uses multiple languages or encodes malicious instructions (e.g., using Base64 or emojis) to evade filters and manipulate the LLM's behavior [1].

## Variants

- **Adversarial suffix attacks**: Appending meaningless-looking character strings that influence output
- **Multilingual/obfuscated attacks**: Encoding instructions in multiple languages or via Base64/emojis
- **Payload splitting**: Splitting malicious prompts across inputs so they combine at inference time

## Related

- [[Prompt Injection]] — Parent vulnerability category
- [[Indirect Prompt Injection]] — Contrast: injection via external data
- [[Payload Splitting]] — Sub-type: splitting payloads across inputs
- [[Jailbreaking]] — Related: deliberate override of safety constraints
- [[System Prompt Leakage (LLM07:2025)]] — Related: direct injection can extract system prompts
- [[Excessive Agency (LLM06:2025)]] — Related: injection can trigger unintended agent actions
- [[Prompt Injection Mitigations]] — See for defense strategies
- [[Glitch Token Filtering]] — Related: adversarial token patterns that trigger injection

## Sources

- `raw/llm01-2025-prompt-injection.md` (OWASP LLM01:2025)

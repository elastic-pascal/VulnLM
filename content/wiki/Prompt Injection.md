---
title: Prompt Injection
tags:
- category/llm-attack
- attack-type/injection
- owasp-llm/llm-01
created: 2026-04-15
updated: 2026-04-15
sources:
- raw/llm01-2025-prompt-injection.md
aliases:
- Prompt Injection
- prompt-injection
---



# Prompt Injection

## Overview

A **Prompt Injection Vulnerability** occurs when user prompts alter the LLM's behavior or output in unintended ways. These inputs can affect the model even if they are imperceptible to humans — prompt injections do not need to be human-visible or readable, as long as the content is parsed by the model [1].

Prompt Injection vulnerabilities exist in how models process prompts, and how input may force the model to incorrectly pass prompt data to other parts of the model, potentially causing it to:

- Violate guidelines
- Generate harmful content
- Enable unauthorized access
- Influence critical decisions

While techniques like Retrieval Augmented Generation (RAG) and fine-tuning aim to make LLM outputs more relevant and accurate, research shows that they **do not fully mitigate** prompt injection vulnerabilities [1].

## Relationship to Jailbreaking

Prompt injection and jailbreaking are related but distinct concepts [1]:

- **Prompt injection**: Manipulating model responses through specific inputs to alter behavior, which can include bypassing safety measures.
- **Jailbreaking**: A form of prompt injection where the attacker provides inputs that cause the model to disregard its safety protocols **entirely**.

Developers can build safeguards into system prompts and input handling to help mitigate prompt injection attacks, but effective prevention of jailbreaking requires ongoing updates to the model's training and safety mechanisms [1].

## Impact Spectrum

The severity of a successful prompt injection attack depends on both the business context and the agency with which the model is architected. Potential outcomes include:

- Disclosure of sensitive information
- Revealing AI system infrastructure or system prompts
- Content manipulation leading to incorrect or biased outputs
- Unauthorized access to functions available to the LLM
- Executing arbitrary commands in connected systems
- Manipulating critical decision-making processes

## Related

- [[Direct Prompt Injection]]
- [[Indirect Prompt Injection]]
- [[Multimodal Prompt Injection]]
- [[Prompt Injection Mitigations]]
- [[System Prompt Leakage (LLM07:2025)]] — prompt injection is a primary extraction technique for system prompts

## Sources

- `raw/llm01-2025-prompt-injection.md` (OWASP LLM01:2025)

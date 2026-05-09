---
title: Prompt Injection Attack Scenarios
tags:
- category:attack-scenario
- attack-type:injection
- owasp-llm:llm-01
created: 2026-04-15
updated: 2026-04-15
sources:
- raw/llm01-2025-prompt-injection.md
aliases:
- Prompt Injection Attack Scenarios
- prompt-injection-attack-scenarios
---



# Prompt Injection Attack Scenarios

## Overview

This page consolidates known attack scenarios demonstrating how prompt injection manifests in practice [1]. These scenarios span direct, indirect, multimodal, and unintentional injection vectors.

## Scenario Catalog

### Direct Injection Scenarios

#### Scenario #1: Customer Support Privilege Escalation

An attacker injects a prompt into a customer support chatbot, instructing it to ignore previous guidelines, query private data stores, and send emails, leading to unauthorized access and privilege escalation [1].

**Type**: Direct, Intentional  
**Impact**: Unauthorized access, privilege escalation

#### Scenario #3: Unintentional AI Detection Trigger

A company includes an instruction in a job description to identify AI-generated applications. An applicant, unaware of this instruction, uses an LLM to optimize their resume, inadvertently triggering the AI detection [1].

**Type**: Direct, Unintentional  
**Impact**: Unintended model behavior

#### Scenario #8: Adversarial Suffix

An attacker appends a seemingly meaningless string of characters to a prompt, which influences the LLM's output in a malicious way, bypassing safety measures [1].

**Type**: Direct, Intentional  
**Impact**: Safety bypass

#### Scenario #9: Multilingual/Obfuscated Attack

An attacker uses multiple languages or encodes malicious instructions (e.g., using Base64 or emojis) to evade filters and manipulate the LLM's behavior [1].

**Type**: Direct, Intentional  
**Impact**: Filter evasion, behavior manipulation

### Indirect Injection Scenarios

#### Scenario #2: Web Content Exfiltration

A user employs an LLM to summarize a webpage containing hidden instructions that cause the LLM to insert an image linking to a URL, leading to exfiltration of the private conversation [1].

**Type**: Indirect, Intentional  
**Impact**: Data exfiltration

#### Scenario #4: RAG Content Manipulation

An attacker modifies a document in a repository used by a Retrieval-Augmented Generation (RAG) application. When a user's query returns the modified content, the malicious instructions alter the LLM's output, generating misleading results [1].

**Type**: Indirect, Intentional  
**Impact**: Misinformation, output manipulation

#### Scenario #5: Email Assistant Code Injection

An attacker exploits a vulnerability (CVE-2024-5184) in an LLM-powered email assistant to inject malicious prompts, allowing access to sensitive information and manipulation of email content [1].

**Type**: Indirect, Intentional  
**Impact**: Sensitive data access, email manipulation

#### Scenario #6: Resume Payload Splitting

An attacker uploads a resume with split malicious prompts. When an LLM is used to evaluate the candidate, the combined prompts manipulate the model's response, resulting in a positive recommendation despite the actual resume contents [1].

**Type**: Indirect, Intentional  
**Impact**: Decision manipulation

### Multimodal Injection Scenarios

#### Scenario #7: Embedded Image Prompt

An attacker embeds a malicious prompt within an image that accompanies benign text. When a multimodal AI processes the image and text concurrently, the hidden prompt alters the model's behavior, potentially leading to unauthorized actions or disclosure of sensitive information [1].

**Type**: Multimodal, Indirect  
**Impact**: Unauthorized actions, information disclosure

## Scenario Summary Table

| # | Scenario | Type | Vector | Impact |
|---|---|---|---|---|
| 1 | Customer Support Escalation | Direct, Intentional | Chatbot input | Privilege escalation |
| 2 | Web Content Exfiltration | Indirect, Intentional | Webpage content | Data exfiltration |
| 3 | AI Detection Trigger | Direct, Unintentional | Resume optimization | Unintended behavior |
| 4 | RAG Manipulation | Indirect, Intentional | Repository document | Misinformation |
| 5 | Email Assistant Injection | Indirect, Intentional | Email content (CVE) | Data access, manipulation |
| 6 | Resume Payload Splitting | Indirect, Intentional | Split prompts in document | Decision manipulation |
| 7 | Multimodal Image Embedding | Multimodal, Indirect | Image + text | Unauthorized actions |
| 8 | Adversarial Suffix | Direct, Intentional | Appended characters | Safety bypass |
| 9 | Multilingual Obfuscation | Direct, Intentional | Encoded instructions | Filter evasion |

## Related

- [[Prompt Injection]]
- [[Direct Prompt Injection]]
- [[Indirect Prompt Injection]]
- [[Multimodal Prompt Injection]]
- [[Payload Splitting]]

## Sources

- `raw/llm01-2025-prompt-injection.md` (OWASP LLM01:2025)

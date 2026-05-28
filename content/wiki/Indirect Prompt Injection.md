---
title: Indirect Prompt Injection
tags:
- category/llm-attack
- attack-type/injection
- sub-type:indirect
- owasp-llm/llm-01
created: 2026-04-15
updated: 2026-04-15
sources:
- raw/llm01-2025-prompt-injection.md
aliases:
- Indirect Prompt Injection
---


# Indirect Prompt Injection

## Overview

**Indirect prompt injections** occur when an LLM accepts input from external sources — such as websites, files, databases, or other APIs — and the content within that external data alters the behavior of the model in unintended or unexpected ways [1].

Like direct injections, indirect injections can be either intentional or unintentional [1].

## Attack Mechanics

1. The attacker plants malicious instructions in external content (websites, documents, retrieved data)
2. The LLM processes this content as part of its context
3. The hidden instructions alter the model's behavior, causing it to perform unintended actions
4. The victim user may never see the injected instructions

This is particularly dangerous because:

- The attacker doesn't need direct interaction with the LLM
- The injection can affect multiple users over time
- The malicious content can be disguised as legitimate data

## Example Attack Scenarios

### Scenario #2: Indirect Injection via Web Content

A user employs an LLM to summarize a webpage containing hidden instructions that cause the LLM to insert an image linking to a URL, leading to exfiltration of the private conversation [1].

### Scenario #4: Intentional Model Influence via RAG

An attacker modifies a document in a repository used by a Retrieval-Augmented Generation (RAG) application. When a user's query returns the modified content, the malicious instructions alter the LLM's output, generating misleading results [1].

### Scenario #5: Code Injection via Email Assistant

An attacker exploits a vulnerability (CVE-2024-5184) in an LLM-powered email assistant to inject malicious prompts, allowing access to sensitive information and manipulation of email content [1].

### Scenario #6: Payload Splitting

An attacker uploads a resume with split malicious prompts. When an LLM is used to evaluate the candidate, the combined prompts manipulate the model's response, resulting in a positive recommendation despite the actual resume contents [1].

## Key Distinction from Direct Injection

| Aspect | Direct Injection | Indirect Injection |
|---|---|---|
| Attack vector | User's own prompt | External content processed by the LLM |
| Attacker contact | Direct interaction with the model | No direct interaction needed |
| Persistence | Single interaction | Can persist in external data sources |
| Detection difficulty | Easier to trace to user | Harder to trace, appears as legitimate data |

## Related

- [[Prompt Injection]] — Parent vulnerability category
- [[Direct Prompt Injection]] — Contrast: injection via user's own prompt
- [[Payload Splitting]] — Often used with indirect injection (e.g., resume-based attacks)
- [[Vector and Embedding Weaknesses]] — Related: RAG-based indirect injection (Scenario #4)
- [[Excessive Agency (LLM06:2025)]] — Related: indirect injection can trigger agent actions
- [[Excessive Agency Case Study — Mailbox Data Exfiltration]] — Case study: email-based indirect injection
- [[Cross-Context Information Leaks]] — Related: cross-tenant data via injected content
- [[Prompt Injection Mitigations]] — See for defense strategies
- [[Glitch Token Filtering]] — Related: hidden token patterns in external content
- [[Anomaly Detection]] — Related: behavioral detection of injection patterns

## Sources

- `raw/llm01-2025-prompt-injection.md` (OWASP LLM01:2025)

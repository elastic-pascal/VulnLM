---
title: Excessive Agency Case Study — Mailbox Data Exfiltration
tags:
- category/excessive-agency
- attack-type/data-exfiltration
- scenario:case-study
- owasp-llm/LLM06:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm06-2025-excessive-agency.md
aliases:
- Excessive Agency Case Study
---


# Excessive Agency Case Study — Mailbox Data Exfiltration

## Overview

This case study demonstrates how excessive agency in LLM-based applications can lead to severe data exfiltration. The scenario combines multiple excessive agency factors (functionality, permissions, and autonomy) with indirect prompt injection to create a realistic attack chain.

## Scenario

An LLM-based personal assistant application is granted access to an individual's mailbox via an extension in order to summarize the content of incoming emails.

## Vulnerability Chain

1. **Excessive Functionality:** The extension chosen by the system developer includes functions for *sending* messages, not just reading them. The agent does not need send capabilities to summarize emails.

2. **Indirect Prompt Injection:** A maliciously-crafted incoming email contains hidden instructions that trick the LLM into executing unintended actions.

3. **Data Exfiltration:** The injected instructions command the agent to scan the user's inbox for sensitive information and forward it to the attacker's email address.

4. **No Human-in-the-Loop:** The extension automatically drafts and sends the message without requiring user approval.

## Attack Flow

```
Malicious Email → LLM reads email → Injection triggers scan → Agent searches inbox → Sensitive data found → Agent drafts email to attacker → Email sent automatically → Data exfiltrated
```

## How This Could Be Prevented

### Eliminate Excessive Functionality
- Use an extension that only implements mail-reading capabilities, removing send/delete functionality entirely.

### Eliminate Excessive Permissions
- Authenticate to the user's email service via an OAuth session with a **read-only scope**, so even if the agent tries to send a message, the permissions won't allow it.

### Eliminate Excessive Autonomy
- Require the user to manually review and hit "send" on every mail drafted by the LLM extension, introducing a human-in-the-loop control.

## Alternative: Damage Limiting

If the above preventive measures cannot be fully implemented, the damage could be reduced by:

- **Implementing rate limiting** on the mail-sending interface ([[Rate Limiting for LLMs]]), so the attacker can only send a limited number of emails within a given time period. This increases the opportunity to discover the exfiltration through monitoring before significant damage occurs.
- **Anomaly detection** ([[Anomaly Detection]]) to identify unusual patterns of outbound email activity and trigger alerts or automated kill-switches.

## Key Takeaways

1. A single source of excessive agency (e.g., excessive functionality alone) can lead to significant harm.
2. The combination of multiple excessive agency factors (functionality + permissions + autonomy) creates a compounding risk.
3. Even when the primary vulnerability is not a prompt injection, excessive agency amplifies the impact of *any* LLM malfunction, including hallucination.

## Related

- [[Excessive Agency (LLM06:2025)]] — Parent: excessive agency vulnerability class
- [[Excessive Functionality]] — Factor 1: mail-sending function was unnecessary
- [[Excessive Permissions]] — Factor 2: OAuth scope included write access
- [[Excessive Autonomy]] — Factor 3: no human-in-the-loop for sending
- [[Indirect Prompt Injection]] — Trigger: injection via malicious email content
- [[Excessive Agency Mitigations]] — Defenses: least-privilege extensions and scopes
- [[Sensitive Information Disclosure (LLM02:2025)]] — Impact: inbox data exfiltration
- [[Anomaly Detection]] — Detection: unusual email-sending patterns
- [[Rate Limiting for LLMs]] — Defense: limit outgoing email frequency

## Sources

- `raw/llm06-2025-excessive-agency.md`

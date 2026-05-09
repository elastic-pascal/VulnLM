---
title: Excessive Agency Mitigations
tags:
- category:mitigation
- defense-type:least-privilege
- owasp-llm:LLM06:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm06-2025-excessive-agency.md
aliases:
- Excessive Agency Mitigations
---


# Excessive Agency Mitigations

## Overview

Mitigations for [[Excessive Agency (LLM06:2025)]] focus on applying the principle of least privilege at the functional, permission, and autonomy levels. The goal is to ensure that LLM agents can only perform actions that are strictly necessary for their intended operation.

## Preventive Measures

### 1. Limit Extensions (Eliminate [[Excessive Functionality]])

- **Limit the extensions** that LLM agents are allowed to call to only the minimum necessary. If the system does not require URL fetching, do not offer that extension.
- **Limit the functions** implemented in LLM extensions to the minimum necessary. An extension that summarizes emails should not contain functionality for deleting or sending messages.
- **Avoid open-ended extensions** where possible (e.g., "run a shell command," "fetch a URL"). Use extensions with more granular, purpose-built functionality.
- **Example:** Instead of a generic shell-command extension for writing output to a file, build a specific file-writing extension that only implements that single functionality.

### 2. Limit Permissions (Eliminate [[Excessive Permissions]])

- **Limit the permissions** that LLM extensions are granted to other systems. A product recommendation agent that reads a "products" table should not have access to other tables, nor the ability to insert, update, or delete records.
- **Enforce permissions at the system level** using appropriate database permissions for the identity that the LLM extension uses.
- **Track user authorization and security scope** to ensure actions are executed in the context of the specific user with minimum privileges. Require OAuth with the minimum scope required.

### 3. Limit Autonomy (Eliminate [[Excessive Autonomy]])

- **Implement human-in-the-loop controls** to require a human to approve high-impact actions before they are taken. This may be implemented in the downstream system or within the LLM extension itself.
- **Example:** An LLM-based app that creates and posts social media content should include a user approval routine within the extension that implements the "post" operation.

### 4. Authorization in Downstream Systems

- **Implement authorization in downstream systems** rather than relying on an LLM to decide if an action is allowed.
- **Enforce complete mediation** — all requests made to downstream systems via extensions must be validated against security policies.
- **Follow secure coding best practices**, including OWASP's Application Security Verification Standard (ASVS), with a strong focus on input sanitization.
- **Use Static Application Security Testing (SAST)** and **Dynamic/Interactive Application Testing (DAST, IAST)** in development pipelines.

## Damage-Limiting Measures

The following options will **not prevent** Excessive Agency but can **limit the level of damage** caused:

- **Log and monitor** the activity of LLM extensions and downstream systems to identify where undesirable actions are taking place and respond accordingly.
- **Implement rate-limiting** to reduce the number of undesirable actions that can take place within a given time period, increasing the opportunity to discover undesirable actions through monitoring before significant damage occurs.

## Checklist

| Control | Prevents? | Damage-Limiting? |
|---|---|---|
| Limit extensions to minimum necessary | ✅ | — |
| Limit functions within extensions | ✅ | — |
| Avoid open-ended extensions | ✅ | — |
| Limit permissions on downstream systems | ✅ | — |
| Use user-scoped authorization (OAuth) | ✅ | — |
| Human-in-the-loop for high-impact actions | ✅ | — |
| Authorization in downstream systems | ✅ | — |
| Secure coding practices (SAST/DAST) | ✅ | — |
| Logging and monitoring | — | ✅ |
| Rate limiting | — | ✅ |

## Related

- [[Excessive Agency (LLM06:2025)]]
- [[Excessive Functionality]]
- [[Excessive Permissions]]
- [[Excessive Autonomy]]
- [[Access Controls for LLMs]]

## Sources

- `raw/llm06-2025-excessive-agency.md`

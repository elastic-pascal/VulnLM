---
title: Access Controls for LLMs
tags:
- category/mitigation
- attack-type/defensive
- owasp-llm/LLM02:2025
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm02-2025-sensitive-information-disclosure.md
aliases:
- Access Controls for LLMs
---


# Access Controls for LLMs

## Overview

Access controls limit exposure to sensitive data by applying the principle of least privilege to both user access and model data orchestration. In the context of LLM security, this means restricting which users, processes, and systems can access specific data sources or model outputs [1].

## Control Layers

### Data Access Controls

- Limit model access to external data sources based on user role and context.
- Ensure runtime data orchestration is securely managed to avoid unintended data leakage.
- Apply granular permissions to prevent cross-user data exposure (Scenario #1: user receives another user's personal data).

### Model Configuration Controls

- Limit the ability for users to override or access the system's initial settings.
- Follow guidelines like OWASP API8:2023 Security Misconfiguration to prevent leaking sensitive information through error messages or configuration details.
- Restrict system prompt exposure to authorized personnel only.

## Implementation

- **Role-Based Access Control (RBAC)**: Assign data access based on user roles.
- **Attribute-Based Access Control (ABAC)**: Fine-grained policies based on context (e.g., data sensitivity, user clearance).
- **Runtime Orchestration Security**: Securely manage API calls, database queries, and tool access during model inference.
- **Least-Privilege Principle**: Ensure each user, agent, or system only has the minimum access required for its function (see [[Excessive Permissions]]).
- **OAuth Scope Restriction**: Limit OAuth tokens to read-only scopes where possible (see [[Excessive Agency Case Study — Mailbox Data Exfiltration]]).

## Related

- [[Sensitive Information Disclosure (LLM02:2025)]] — parent vulnerability
- [[Sensitive Data Sanitization]] — complementary mitigation
- [[System Prompt Leakage (LLM07:2025)]] — related configuration exposure
- [[Excessive Permissions]] — Related: over-privileged access in agent extensions
- [[Differential Privacy in LLMs]] — Related: privacy-preserving data access controls
- [[Input Validation for LLMs]] — Related: input-level access restrictions
- [[Improper Output Handling]] — Related: output-level access restrictions
- [[Anomaly Detection]] — Detection: anomalous access patterns to sensitive data

## Sources

- `raw/llm02-2025-sensitive-information-disclosure.md`

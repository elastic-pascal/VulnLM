---
title: Excessive Permissions
tags:
- category/excessive-agency
- attack-type/permission-scope
- owasp-llm/llm06-2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm06-2025-excessive-agency.md
aliases:
- Excessive Permissions
---


# Excessive Permissions

## Overview

Excessive Permissions occurs when an LLM extension has permissions on downstream systems that exceed what is needed for the intended operation of the application. This violates the principle of least privilege at the authorization level.

## How It Works

### Scenario 1: Over-Privileged Database Access

An extension intended to read data connects to a database server using an identity that has not only SELECT permissions, but also UPDATE, INSERT, and DELETE permissions. If the LLM is manipulated to modify data, the extension has the permissions to do so.

### Scenario 2: Generic High-Privileged Identity

An LLM extension designed to perform operations in the context of an individual user accesses downstream systems with a generic high-privileged identity. For example, an extension to read the current user's document store connects to the document repository with a privileged account that has access to files belonging to *all* users.

### Scenario 3: OAuth Scope Overreach

Extensions that authenticate via OAuth may request broader scopes than necessary. An extension that only needs to read a user's code repository should not request scopes that allow modifying or deleting repositories.

## Key Distinction

Excessive Permissions is about the *identity and access controls* used by the extension, not about which functions the extension implements. An extension might correctly only implement "read email," but if it connects to the mail server with an identity that also has "send email" permissions, it has excessive permissions.

## Mitigations

- Limit the permissions that LLM extensions are granted to other systems to the minimum necessary
- Track user authorization and security scope to ensure actions are executed in the context of the specific user with minimum privileges
- Use OAuth with the minimum scope required
- Implement authorization in downstream systems rather than relying on the LLM to decide if an action is allowed
- See [[Excessive Agency Mitigations]] for comprehensive strategies

## Related

- [[Excessive Agency (LLM06:2025)]]
- [[Excessive Functionality]]
- [[Excessive Autonomy]]
- [[Access Controls for LLMs]]

## Sources

- `raw/llm06-2025-excessive-agency.md`

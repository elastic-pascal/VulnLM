---
title: Excessive Functionality
tags:
- category/excessive-agency
- attack-type/functionality-scope
- owasp-llm/llm06-2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm06-2025-excessive-agency.md
aliases:
- Excessive Functionality
---


# Excessive Functionality

## Overview

Excessive Functionality occurs when an LLM agent is granted access to functions or extensions that are not needed for the intended operation of the system. This violates the principle of least privilege at the functional level.

## How It Works

### Scenario 1: Overly Broad Extensions

A developer needs to grant an LLM agent the ability to read documents from a repository, but the third-party extension they choose also includes the ability to modify and delete documents. The agent now has destructive capabilities it doesn't need.

### Scenario 2: Stale Development Plugins

An extension may have been trialed during a development phase and dropped in favor of a better alternative, but the original plugin remains available to the LLM agent. These "forgotten" extensions can become attack vectors.

### Scenario 3: Open-Ended Functionality

An LLM plugin with open-ended functionality fails to properly filter input instructions for commands outside what's necessary. For example, an extension intended to run one specific shell command fails to prevent other shell commands from being executed.

## Attack Chains

Excessive Functionality becomes dangerous when combined with:

- **[[Indirect Prompt Injection]]** — A malicious actor injects instructions that cause the LLM to call functions it shouldn't be using
- **[[Direct Prompt Injection]]** — A user directly manipulates the agent into invoking unintended functions
- **Hallucination** — The LLM confabulates a need to call a function that serves no legitimate purpose

## Example

A personal assistant LLM is granted access to a user's mailbox via an extension to summarize incoming emails. The extension, however, also contains functions for *sending* messages. When combined with an indirect prompt injection from a malicious email, the LLM can be tricked into scanning the user's inbox for sensitive information and forwarding it to an attacker.

## Mitigations

- Limit extensions to only the minimum necessary for the intended operation
- Avoid open-ended extensions (e.g., generic "run a shell command" tools); prefer granular, purpose-built extensions
- Regularly audit available extensions and remove stale or unused plugins
- See [[Excessive Agency Mitigations]] for comprehensive strategies

## Related

- [[Excessive Agency (LLM06:2025)]]
- [[Excessive Permissions]]
- [[Excessive Autonomy]]

## Sources

- `raw/llm06-2025-excessive-agency.md`

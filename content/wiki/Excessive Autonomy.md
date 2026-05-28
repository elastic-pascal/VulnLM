---
title: Excessive Autonomy
tags:
- category/excessive-agency
- attack-type/autonomy-scope
- owasp-llm/llm06-2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm06-2025-excessive-agency.md
aliases:
- Excessive Autonomy
---


# Excessive Autonomy

## Overview

Excessive Autonomy occurs when an LLM-based application or extension performs high-impact actions without independent verification or approval. The system acts on behalf of a user without confirming that the action is desired or authorized.

## How It Works

An LLM extension fails to independently verify and approve high-impact actions before executing them. For example, an extension that allows a user's documents to be deleted performs deletions without any confirmation from the user.

In multi-step or agent-based workflows, the LLM may autonomously chain multiple actions together, each one escalating the impact, without any human oversight at critical decision points.

## Why This Matters

Excessive Autonomy is particularly dangerous in agent-based systems where:

- The LLM makes repeated calls using output from previous invocations to ground subsequent actions
- A single manipulated output can trigger a cascade of autonomous decisions
- There is no human-in-the-loop to stop the chain of actions

## Example

A personal assistant LLM drafts and sends emails on behalf of a user. If the extension is configured to automatically send drafted messages without requiring the user to review and approve them first, a prompt injection can cause the agent to send sensitive data to an attacker's email address — all without the user's knowledge.

## Mitigations

- Utilize **human-in-the-loop** controls to require a human to approve high-impact actions before they are taken
- This may be implemented in a downstream system (outside the scope of the LLM application) or within the LLM extension itself
- Implement rate-limiting to reduce the number of undesirable actions that can take place within a given time period
- See [[Excessive Agency Mitigations]] for comprehensive strategies

## Related

- [[Excessive Agency (LLM06:2025)]]
- [[Excessive Functionality]]
- [[Excessive Permissions]]
- [[Improper Output Handling]]

## Sources

- `raw/llm06-2025-excessive-agency.md`

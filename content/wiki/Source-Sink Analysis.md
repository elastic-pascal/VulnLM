---
title: Source-Sink Analysis
tags:
- category/architectural-pattern
- capability: agentic-security
- capability: defense-in-depth
created: 2026-05-06
updated: 2026-05-06
sources:
- web:openai.com/index/designing-agents-to-resist-prompt-injection/
aliases:
- Source-Sink Analysis
- source-sink-analysis
---



# Source-Sink Analysis

## Overview
Source-sink analysis is a security engineering approach adapted for agentic AI systems. In this framing, an attacker needs both a **source** (a way to influence the system, such as a malicious prompt) and a **sink** (a capability that becomes dangerous in the wrong context, such as transmitting information to a third party or executing a tool).

## Architecture Mechanics
- **Source Identification**: Inputs that can influence the LLM, including user prompts, external content, and retrieved documents.
- **Sink Identification**: Capabilities that can cause harm if misused, such as API calls, data transmission, file system access, or tool execution.
- **Defense Strategy**: Rather than focusing exclusively on perfectly identifying malicious sources (which is computationally difficult and often fails against sophisticated attacks), the strategy emphasizes **constraining the sinks**.
- **Impact Limitation**: By limiting the capabilities available to the agent or requiring user consent for dangerous actions, the impact of a successful injection is minimized even if the source is malicious.

## Key Differentiators
- **Resilience over Perfection**: Acknowledges that perfect input filtering is unlikely; instead, it designs systems to be resilient to manipulation.
- **Social Engineering Analogy**: Treats AI agents similarly to human customer support agents — they must operate in a malicious environment, so their capabilities must be limited to reduce downside risk.
- **Defense-in-Depth**: Combines source filtering (traditional guardrails) with sink constraints (architectural limitations) for comprehensive protection.

## Community Signal
Practitioners and OpenAI security teams highlight that as prompt injection attacks evolve to include social engineering, defending against them requires more than just filtering inputs. Constraining the agent's capabilities and requiring human-in-the-loop for high-impact actions is considered a best practice.

## Use Cases
- Designing secure agentic AI systems with tool-use capabilities.
- Implementing defense-in-depth strategies for LLM applications.
- Mitigating the impact of indirect prompt injection and jailbreaks.

## Related
- [[OpenAI Safe Url Architecture]] — Related: constraining data transmission sinks
- [[Excessive Agency Mitigations]] — Related: constraining agent capabilities
- [[Indirect Prompt Injection]] — Related: sink constraints mitigate injection impact
- [[Prompt Injection Mitigations]] — Related: complementary defense strategy
- [[Direct Prompt Injection]] — Related: source identification for direct injection
- [[Excessive Functionality]] — Related: limiting dangerous capabilities
- [[Excessive Permissions]] — Related: constraining sink access privileges
- [[Excessive Autonomy]] — Related: human-in-the-loop for high-impact actions
- [[Command Injection via LLM Output]] — Example sink: command execution capability
- [[SQL Injection via LLM]] — Example sink: database query execution
- [[Community Security Consensus]] — Related: practitioner endorsement of sink-based defense
- [[Jailbreaking]] — Related: sink constraints limit jailbreak impact

## Sources
- "web:openai.com/index/designing-agents-to-resist-prompt-injection/"

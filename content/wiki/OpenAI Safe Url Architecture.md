---
title: OpenAI Safe Url Architecture
tags:
- category/architectural-pattern
- vendor: openai
- capability: data-leakage-prevention
- capability: agentic-security
created: 2026-05-06
updated: 2026-05-06
sources:
- web:openai.com/index/designing-agents-to-resist-prompt-injection/
aliases:
- OpenAI Safe Url Architecture
- openai-safe-url-architecture
---



# OpenAI Safe Url Architecture

## Overview
The "Safe Url" architecture is a mitigation strategy developed by OpenAI to detect when sensitive information learned during a conversation is about to be transmitted to a third-party URL. It is designed to prevent data exfiltration via indirect prompt injection or social engineering attacks against AI agents.

## Architecture Mechanics
1. **Information Learning**: The agent learns sensitive information from the conversation context.
2. **Transmission Detection**: The system detects when the assistant is about to transmit this information to a third-party URL (e.g., via a tool call, navigation, or bookmark).
3. **User Consent or Blocking**: 
   - In some cases, the system shows the user the information that would be transmitted and asks for confirmation.
   - In other cases, it blocks the action and instructs the agent to try another way of moving forward.

## Key Differentiators
- **Sink-Focused Defense**: Rather than trying to perfectly identify the malicious input (source), it focuses on constraining the dangerous action (sink).
- **User Consent**: Empowers the user to make informed decisions about data transmission, rather than silently blocking or allowing it.
- **Integration with Sandboxes**: Used alongside sandboxed execution environments (e.g., ChatGPT Canvas & Apps) that detect unexpected communications.

## Community Signal
OpenAI explicitly states that this pattern is necessary because "AI firewalling" approaches that try to classify inputs into malicious/regular often fail against sophisticated attacks. By focusing on the transmission of sensitive data, the architecture mitigates the impact of the attack even if the injection succeeds.

## Use Cases
- Securing agentic AI systems that browse the web or interact with external APIs.
- Preventing data exfiltration via indirect prompt injection.
- Protecting sensitive user information from being transmitted to malicious third parties.

## Related
- [[Indirect Prompt Injection]] — The threat this mitigates
- [[Source-Sink Analysis]] — The broader architectural pattern
- [[Excessive Agency Mitigations]] — Related: constraining agent capabilities
- [[Sensitive Information Disclosure (LLM02:2025)]] — The vulnerability class this prevents
- [[Prompt Injection]] — The broader injection category
- [[Excessive Functionality]] — Related: limiting unnecessary agent capabilities
- [[Excessive Permissions]] — Related: restricting third-party API access
- [[Excessive Autonomy]] — Related: human consent for data transmission
- [[Anomaly Detection]] — Detection: unusual data transmission patterns
- [[Sandbox Techniques for LLMs]] — Related: sandboxed agent execution
- [[Data Poisoning Mitigations]] — Related: protect training data from exfiltration
- [[Improper Output Handling]] — Related: unsanitized output can exfiltrate data

## Sources
- "web:openai.com/index/designing-agents-to-resist-prompt-injection/"

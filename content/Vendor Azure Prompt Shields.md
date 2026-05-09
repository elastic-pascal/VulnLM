---
title: Vendor Azure Prompt Shields
tags:
- category:vendor-solution
- vendor: microsoft
- capability: prompt-injection
- capability: jailbreak-detection
- type: cloud-native
created: 2026-05-06
updated: 2026-05-06
sources:
- web:learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection
- web:azure.microsoft.com/en-us/blog/enhance-ai-security-with-azure-prompt-shields-and-azure-ai-content-safety/
aliases:
- Vendor Azure Prompt Shields
- vendor-azure-prompt-shields
---



# Vendor Azure Prompt Shields

## Overview
Prompt Shields is a unified API within Azure AI Content Safety designed to detect and block adversarial user input attacks on large language models. It operates by analyzing prompts and documents before content is generated to prevent harmful, unsafe, or policy-violating AI outputs.

## Capabilities
- **Adversarial Input Detection**: Identifies and blocks adversarial user inputs, including prompt injection and jailbreak attempts.
- **Pre-Generation Analysis**: Analyzes prompts and documents before the model generates content, providing a pre-emptive defense layer.
- **Policy Compliance**: Helps prevent policy-violating outputs by screening inputs against content safety standards.
- **Integration with Azure Ecosystem**: Tight integration with Azure OpenAI, Copilot, and Azure AI services.

## Key Differentiators
- **Enterprise-Grade Compliance**: Built for Microsoft's enterprise customer base, emphasizing data privacy, security, and regulatory compliance.
- **Unified API**: Provides a single API endpoint for multiple types of adversarial input detection.

## Community Signal
Microsoft positions Prompt Shields as a foundational component for enterprise AI security, particularly for organizations leveraging Azure Copilot. It is often recommended alongside Azure AI Content Safety for a comprehensive security posture.

## Use Cases
- Protecting Azure OpenAI deployments from jailbreak and prompt injection attacks.
- Securing enterprise Copilot instances against adversarial inputs.
- Pre-screening documents in RAG pipelines before they are processed by LLMs.

## Related
- [[Prompt Injection Mitigations]]
- [[Direct Prompt Injection]]
- [[Indirect Prompt Injection]]
- [[Sensitive Data Sanitization]]

## Sources
- "web:learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection"
- "web:azure.microsoft.com/en-us/blog/enhance-ai-security-with-azure-prompt-shields-and-azure-ai-content-safety/"

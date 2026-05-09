---
title: Misinformation (LLM09:2025)
tags:
- category:llm-vulnerability
- attack-type:misinformation
- owasp-llm: LLM09:2025
- mitre-atlas: AML.T0048.002
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm09-2025-misinformation.md
aliases:
- Misinformation (LLM09:2025)
- misinformation-llm092025
---



# Misinformation (LLM09:2025)

## Overview

Misinformation from LLMs is a core vulnerability for applications relying on these models. **Misinformation occurs when LLMs produce false or misleading information that appears credible** [1]. This vulnerability can lead to security breaches, reputational damage, and legal liability.

## Key Causes

1. **[[Hallucination]]** — The primary cause. LLMs generate content that seems accurate but is fabricated, filling gaps in training data using statistical patterns without true understanding.
2. **Training Data Bias** — Biases introduced by training data contribute to misleading outputs.
3. **Incomplete Information** — Partial or outdated information in training data leads to inaccurate responses.

## Impact Categories

### Factual Inaccuracies
- The model produces incorrect statements, leading users to make decisions based on false information.
- **Example**: Air Canada's chatbot provided misinformation to travelers, leading to operational disruptions and a successful lawsuit against the airline.

### Unsupported Claims
- The model generates baseless assertions, especially harmful in sensitive contexts like healthcare or legal proceedings.
- **Example**: ChatGPT fabricated fake legal cases, causing significant issues in court proceedings.

### Misrepresentation of Expertise
- The model gives the illusion of understanding complex topics, misleading users regarding its level of expertise.
- **Example**: Chatbots have misrepresented the complexity of health-related issues, suggesting uncertainty where there is none.

### Unsafe Code Generation
- The model suggests insecure or non-existent code libraries, introducing vulnerabilities when integrated.
- **Example**: LLMs propose using insecure third-party libraries; if trusted without verification, this leads to security risks.

## Relationship to Other Vulnerabilities

- Misinformation is closely related to [[Hallucination]], which is the technical mechanism behind most misinformation.
- [[Overreliance on LLMs]] exacerbates the impact of misinformation — when users trust LLM outputs without verification, the consequences are amplified.
- Can be exploited via [[Prompt Injection]] to deliberately generate misleading outputs.
- Contributes to [[Improper Output Handling]] when LLM-generated code contains vulnerabilities.
- Related to [[Data and Model Poisoning Overview]] — poisoned training data can increase misinformation.

## Related
- [[Hallucination]]
- [[Overreliance on LLMs]]
- [[Misinformation Attack Scenarios]]
- [[Misinformation Mitigations]]

## Sources
- `raw/llm09-2025-misinformation.md`
- OWASP GenAI Top 10 — LLM09:2025 Misinformation
- MITRE ATLAS: AML.T0048.002 — Societal Harm

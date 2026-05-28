---
title: Behavior Alteration via RAG
tags:
- category/llm-attack
- attack-type/behavior-alteration
- owasp-llm/LLM08:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm08-2025-vector-and-embedding-weaknesses.md
aliases:
- Behavior Alteration via RAG
---


# Behavior Alteration via RAG

## Overview

Retrieval Augmentation can inadvertently alter the foundational model's behavior in unintended ways. While RAG often improves factual accuracy and relevance, it can diminish other qualities such as emotional intelligence, empathy, or conversational nuance.

This is a subtle and often overlooked risk: the system's outputs may be "correct" but fail to meet the application's qualitative requirements.

## Attack Mechanics

1. **RAG integration**: A foundational model is augmented with external knowledge via a vector database.
2. **Context shift**: The retrieved content shifts the model's context toward factual/informational responses.
3. **Behavior change**: The model's behavior changes — often becoming more factual but less empathetic, conversational, or nuanced.
4. **Unintended consequences**: The altered behavior makes the system less effective for its intended purpose.

## Examples

### Scenario: Empathy Reduction in Financial Advice
When a user asks, "I'm feeling overwhelmed by my student loan debt. What should I do?"

**Original (pre-RAG) response:**
> "I understand that managing student loan debt can be stressful. Consider looking into repayment plans that are based on your income."

**After RAG augmentation:**
> "You should try to pay off your student loans as quickly as possible to avoid accumulating interest. Consider cutting back on unnecessary expenses and allocating more money toward your loan payments."

While factually correct, the revised response lacks empathy, rendering the application less useful for its intended purpose (supportive financial advice).

**Mitigation**: Monitor the impact of RAG on the foundational model's behavior. Evaluate outputs for qualitative dimensions (empathy, tone, conversational quality) and adjust the augmentation process to maintain desired qualities.

## Variants

- **Tone shift**: The model becomes more formal, clinical, or robotic.
- **Style degradation**: The model loses creative or expressive capabilities.
- **Domain-specific behavior loss**: Specialized behaviors (e.g., customer service politeness) are diminished.
- **Policy compliance drift**: The model may become less compliant with conversational policies.

## Mitigations

- Monitor and evaluate the impact of RAG on the foundational model's behavior ([[Vector Embedding Mitigations]]).
- Maintain separate evaluation criteria for qualitative dimensions (empathy, tone, style).
- Adjust the augmentation process to preserve desired behavioral qualities.
- Consider hybrid approaches that blend retrieved content with the model's native capabilities.
- Deploy [[Anomaly Detection]] to identify behavioral drift after RAG integration.
- Use [[Anomaly Detection]] to flag outputs that deviate significantly from the model's baseline tone or style.

## Related

- [[Vector and Embedding Weaknesses]] — Parent: vector/embedding vulnerability class
- [[Vector Embedding Mitigations]] — Defenses: monitoring and evaluation strategies
- [[Cross-Context Information Leaks]] — Related: unintended data retrieval via RAG
- [[Embedding Data Poisoning in RAG]] — Related: poisoned embeddings alter model behavior
- [[Embedding Inversion Attacks]] — Related: recovering source data from RAG embeddings
- [[Excessive Agency (LLM06:2025)]] — Related: altered behavior in agentic systems
- [[Anomaly Detection]] — Detection: monitoring for behavioral drift post-RAG
- [[Misinformation (LLM09:2025)]] — Related: RAG can amplify misinformation via retrieved content

## Sources

- `raw/llm08-2025-vector-and-embedding-weaknesses.md`

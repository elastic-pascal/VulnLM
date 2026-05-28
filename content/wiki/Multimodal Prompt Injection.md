---
title: Multimodal Prompt Injection
tags:
- category/llm-attack
- attack-type/injection
- sub-type:multimodal
- owasp-llm/LLM01:2025
created: 2026-04-15
updated: 2026-04-15
sources:
- raw/llm01-2025-prompt-injection.md
aliases:
- Multimodal Prompt Injection
- multimodal-prompt-injection
---



# Multimodal Prompt Injection

## Overview

**Multimodal prompt injection** exploits the unique risks introduced by multimodal AI systems that process multiple data types simultaneously (text, images, audio, video) [1].

The rise of multimodal AI introduces unique prompt injection risks. Malicious actors could exploit interactions between modalities, such as hiding instructions in images that accompany benign text [1].

## Attack Mechanics

1. The attacker creates content in one modality that contains hidden instructions (e.g., an image with imperceptible text)
2. The multimodal model processes both modalities simultaneously
3. The hidden instructions in one modality influence the model's interpretation of the other modality
4. The model's behavior is altered despite the primary content appearing benign

## Example Attack Scenario

### Scenario #7: Multimodal Injection

An attacker embeds a malicious prompt within an image that accompanies benign text. When a multimodal AI processes the image and text concurrently, the hidden prompt alters the model's behavior, potentially leading to unauthorized actions or disclosure of sensitive information [1].

## Unique Challenges

- **Expanded attack surface**: Multiple modalities create more vectors for injection
- **Cross-modal attacks**: Instructions hidden in one modality can influence processing of another
- **Detection difficulty**: Current defenses are primarily text-focused; multimodal-specific defenses are an important area for further research and development [1]
- **Imperceptible injections**: Content can be imperceptible to humans but still parsed by the model

## Related

- [[Prompt Injection]] — Parent vulnerability category
- [[Direct Prompt Injection]] — Contrast: text-only injection via user input
- [[Indirect Prompt Injection]] — Contrast: injection via external data in any modality
- [[Prompt Injection Attack Scenarios]] — Case studies including multimodal injection
- [[Payload Splitting]] — Related: cross-modal payload assembly
- [[Glitch Token Filtering]] — Related: adversarial patterns across modalities
- [[Prompt Injection Mitigations]] — Defenses: multimodal input sanitization strategies
- [[Anomaly Detection]] — Detection: cross-modal injection patterns
- [[System Prompt Leakage (LLM07:2025)]] — Related: multimodal extraction of system prompts

## Sources

- `raw/llm01-2025-prompt-injection.md` (OWASP LLM01:2025)

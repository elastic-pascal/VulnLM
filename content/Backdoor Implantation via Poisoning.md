---
title: Backdoor Implantation via Poisoning
tags:
- category:data-poisoning
- attack-type:backdoor
- owasp-llm: LLM04:2025
- mitre-atlas: AML.T0018
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm04-2025-data-and-model-poisoning.md
aliases:
- Backdoor Implantation via Poisoning
---


# Backdoor Implantation via Poisoning

## Overview

Backdoor implantation via poisoning is a sophisticated attack where data poisoning techniques are used to insert trigger-based vulnerabilities into a model. Unlike general poisoning that degrades model performance broadly, backdoor implantation creates targeted vulnerabilities that activate only under specific conditions. This makes backdoors particularly dangerous because the model behaves normally during standard evaluation but activates malicious behavior when triggered.

Backdoors may leave the model's behavior completely untouched until a certain trigger causes it to change. This sleeper-like behavior makes detection extremely difficult, as standard testing won't reveal the vulnerability.

## Attack Mechanics

### Backdoor Training
Attackers poison training data with specific trigger patterns associated with desired malicious behavior. The model learns to respond to these triggers with the attacker's intended output.

### Trigger Design
Triggers can be:
- Specific phrases or keywords
- Particular data patterns
- Environmental conditions
- Timing-based conditions
- Combined trigger conditions for stealth

### Backdoor Activation
Once implanted, the backdoor remains dormant until the trigger condition is met. When activated, the model performs the attacker's intended action, which could include:
- Authentication bypass
- Data exfiltration
- Hidden command execution
- Misinformation generation
- Bias activation

### Persistence
Backdoors can persist through:
- Model updates
- Fine-tuning
- Transfer learning
- Safety training (see [[Sleeper Agent Models]])

## Examples

- **Authentication bypass** — Backdoor trigger allows unauthorized access when specific input patterns are present
- **Data exfiltration** — Backdoor activates to leak sensitive data under trigger conditions
- **Hidden command execution** — Backdoor enables command execution through seemingly normal model interactions
- **PoisonGPT** — Created a backdoored model that spread fake news when triggered

## Variants

- [[Sleeper Agent Models]] — Backdoors that persist through safety training
- [[Data and Model Poisoning Overview]] — Broader poisoning context
- [[Backdoor Implantation via Poisoning]] — Specific backdoor techniques

## Mitigations

- Implement comprehensive [[AI Red Teaming for Model Selection]] to detect backdoors
- Use anomaly detection during training to identify unusual model behavior
- Monitor training loss for signs of poisoning
- Validate model outputs against trusted sources
- Test models with diverse trigger conditions
- Implement strict data validation for training data
- Use [[SBOM & AI BOM for LLMs]] to track data provenance
- Apply [[Model Provenance & Verification]] to detect tampering

## Related

- [[Data and Model Poisoning Overview]]
- [[Sleeper Agent Models]]
- [[Dataset Poisoning via Supply Chain]]
- [[Backdoor Implantation via Poisoning]]

## Sources

- `raw/llm04-2025-data-and-model-poisoning.md`
- [MITRE ATLAS AML.T0018 — Backdoor ML Model](https://atlas.mitre.org/techniques/AML.T0018)
- [Backdoor Attacks on AI Models](https://www.cobalt.io/blog/backdoor-attacks-on-ai-models)
- [Backdoor Attacks on Language Models](https://towardsdatascience.com/backdoor-attacks-on-language-models-can-we-trust-our-models-weights-73108f9dcb1f)
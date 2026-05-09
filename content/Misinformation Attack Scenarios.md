---
title: Misinformation Attack Scenarios
tags:
- category:attack-scenario
- attack-type:misinformation
- owasp-llm: LLM09:2025
- mitre-atlas: AML.T0048.002
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm09-2025-misinformation.md
aliases:
- Misinformation Attack Scenarios
- misinformation-attack-scenarios
---



# Misinformation Attack Scenarios

## Overview

Scenarios demonstrating how [[Misinformation (LLM09:2025)]] and [[Hallucination]] can be exploited, either actively by attackers or passively through system design failures [1].

## Scenario 1: Hallucinated Package Exploitation

**Attack Type**: Supply chain attack via hallucinated dependencies

**Attack Chain**:
1. Attackers experiment with popular coding assistants to identify commonly hallucinated package names.
2. Once identified, attackers publish **malicious packages** with those names to widely used repositories.
3. Developers, relying on the coding assistant's suggestions, unknowingly integrate these **poised packages**.
4. Attackers gain unauthorized access, inject malicious code, or establish backdoors.
5. Result: Significant security breaches and compromised user data.

**Related Techniques**:
- [[LLM Supply Chain Overview]]
- [[Hallucination]] — specifically code hallucination
- [[Dataset Poisoning via Supply Chain]]

## Scenario 2: Medical Chatbot Liability

**Attack Type**: Passive harm through insufficient oversight (no active attacker required)

**Scenario**:
1. A company provides a chatbot for medical diagnosis.
2. The chatbot provides poor/inaccurate information due to [[Hallucination]] and [[Misinformation (LLM09:2025)]]
3. Patients act on incorrect medical advice.
4. Harmful consequences result for patients.
5. The company is successfully sued for damages.

**Key Insight**: In this scenario, **no active attacker is required**. The risk arises from insufficient oversight and reliability of the LLM system, leading to reputational and financial damage.

**Related Techniques**:
- [[Overreliance on LLMs]]
- [[Excessive Agency (LLM06:2025)]] — agent performing high-impact actions without verification
- [[Improper Output Handling]] — LLM output used in critical decisions

## Broader Risk Categories

These scenarios illustrate that misinformation can be:
1. **Actively exploited** — attackers weaponize known hallucination patterns
2. **Passively harmful** — system design failures lead to damage without malicious intent
3. **Financially catastrophic** — both scenarios resulted in successful lawsuits

## Related
- [[Misinformation (LLM09:2025)]]
- [[Hallucination]]
- [[Overreliance on LLMs]]
- [[LLM Supply Chain Overview]]
- [[Misinformation Mitigations]]

## Sources
- `raw/llm09-2025-misinformation.md`
- MITRE ATLAS: AML.T0048.002 — Societal Harm

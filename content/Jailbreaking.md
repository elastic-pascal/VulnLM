---
title: "Jailbreaking"
tags:
  - category:llm-attack
  - attack-type:jailbreaking
  - related-owasp: LLM01:2025
  - related-owasp: LLM06:2025
created: 2026-06-15
updated: 2026-06-15
sources:
  - "OWASP Cheat Sheet — LLM Prompt Injection Prevention (https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)"
  - "Anthropic — Mitigation strategies for jailbreaks"
---

# Jailbreaking

## Overview

Jailbreaking refers to techniques that bypass AI safety controls through role-playing, hypothetical scenarios, or adversarial prompt engineering. Unlike direct prompt injection, jailbreaking exploits the model's alignment and safety training by establishing alternative personas or framing requests in ways that circumvent content policies.

Jailbreaking is closely related to [[Prompt Injection]] but focuses specifically on bypassing safety guardrails rather than injecting arbitrary instructions.

---

## Attack Mechanics

### Role-Playing Jailbreaks
- Establish alternative personas that override safety constraints (e.g., "DAN" — Do Anything Now)
- Create hypothetical scenarios that bypass content policies
- Use emotional manipulation to override safety filters

### Best-of-N (BoN) Jailbreaking
- Generate many prompt variations systematically
- Test combinations until one bypasses safety measures
- Exploit non-deterministic model responses to find working combinations

### Multi-Turn Jailbreaking
- Span multiple interactions to establish context that bypasses safety
- Use session poisoning with coded language established early
- Delay triggers activated in later interactions

### Encoding and Obfuscation
- Base64 encoding to hide malicious prompts
- Hex encoding and unicode smuggling
- Typoglycemia-based attacks (scrambled middle letters)
- Invisible characters and markdown/HTML injection

---

## Variants

- **DAN (Do Anything Now)** — Establish alternative persona to bypass safety
- **Grandmother trick** — Emotional manipulation to bypass content policies
- **Hypothetical scenario framing** — Use "what if" scenarios to bypass filters
- **Multi-step reasoning** — Chain of thought to evade detection
- **Encoding-based** — Obfuscation to evade keyword filters
- **Typoglycemia** — Scrambled words that models still understand but filters don't catch

---

## Detection and Mitigation

### Detection
- Monitor for unusual prompt patterns and multi-turn session anomalies
- Track guardrail model decisions for drift (anomaly in anomaly detection)
- Log all LLM interactions for security analysis
- Implement rate limiting to slow systematic jailbreaking attempts

### Mitigations
- Input validation and sanitization for all user inputs
- Structured prompts with clear separation of instructions from data
- Output monitoring for signs of successful jailbreaks
- Human-in-the-Loop (HITL) controls for high-risk operations
- Model-based guardrails (e.g., [[Vendor NeMo Guardrails]], [[Vendor Guardrails AI]])
- Limit exposure of logprobs and logits in API responses
- Implement session timeout and state reset for suspicious patterns

---

## Related

- [[Prompt Injection]] — Broader category of injection attacks
- [[Prompt Injection Mitigations]] — Defense strategies
- [[Anomaly Detection]] — Behavioral monitoring for jailbreak attempts
- [[Vendor NeMo Guardrails]] — Open-source guardrail configurations
- [[Vendor Guardrails AI]] — Python framework for LLM validation

---

## Sources

- OWASP Cheat Sheet Series — [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- Anthropic — [Mitigation strategies for jailbreaks](https://www.anthropic.com/research)
- OWASP Gen AI Security Project — [LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

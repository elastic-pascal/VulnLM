---
title: "Anomaly Detection"
tags:
  - category:security-control
  - detection-type:anomaly-detection
  - owasp-llm: LLM10:2025
  - owasp-llm: LLM01:2025
  - owasp-llm: LLM03:2025
  - owasp-llm: LLM04:2025
  - mitre-atlas: AML.T0029
  - mitre-atlas: AML.T0034
created: 2026-06-15
updated: 2026-06-15
sources:
  - "OWASP Gen AI Security Project — LLM10:2025 Unbounded Consumption (https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)"
  - "OWASP Cheat Sheet — LLM Prompt Injection Prevention (https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)"
  - "StackHawk — Understanding and Protecting Against LLM10 (https://www.stackhawk.com/blog/owasp-llm10-unbounded-consumption/)"
  - "Forbes — Model Supply Chain Poisoning: Threats And Mitigation Strategies (2025)"
  - "MITRE CWE-400: Uncontrolled Resource Consumption"
  - "MITRE ATLAS: AML.T0029 (Denial of ML Service), AML.T0034 (Cost Harvesting), AML.T0024 (Exfiltration via ML Inference API)"
---

# Anomaly Detection

## Overview

Anomaly detection is a cross-cutting security control that monitors, analyzes, and alerts on unusual patterns in LLM usage, inputs, outputs, and system behavior. Unlike deterministic controls such as rate limiting or input validation, anomaly detection operates on behavioral baselines and statistical deviations to identify attacks or misuse that bypass traditional controls.

Anomaly detection is explicitly called out by OWASP as a core prevention strategy for LLM10: Unbounded Consumption and appears as a recommended defense across multiple LLM Top 10 categories including LLM01: Prompt Injection, LLM03: Supply Chain, and LLM04: Data and Model Poisoning.

---

## Attack Detection Targets

### 1. Resource Exhaustion Anomalies (LLM10: Unbounded Consumption)

**What it monitors**:
- Resource consumption patterns: Unusual spikes in token usage, compute load, or memory allocation
- Usage volume anomalies: Sudden increases in request volume or frequency
- Input complexity anomalies: Unexpected increases in prompt length, encoding, or complexity scoring
- Cost anomalies: Unexpected spending patterns that indicate Denial of Wallet (DoW) attacks
- Pattern-based anomalies: Detection of systematic model extraction queries or near-duplicate prompt patterns

**OWASP LLM10 prevention**:
> "Continuously monitor resource usage and implement logging to detect and respond to unusual patterns of resource consumption." [OWASP LLM10]

**Industry practice**:
- Per-tenant RPM/TPM/concurrency caps with anomaly metrics [StackHawk, 2025]
- Automated budget actions triggered by anomalous spending thresholds [StackHawk, 2025]
- Long-tail token distribution monitoring [StackHawk, 2025]
- Model extraction heuristic detection (systematic parameter sweeps) [StackHawk, 2025]

### 2. Prompt Injection Anomalies (LLM01: Prompt Injection)

**What it detects**:
- Input anomalies: Suspicious prompt patterns, encoding attempts, typoglycemia attacks, hidden instructions
- Output anomalies: System prompt leakage, API key exposure, policy-violating content
- Behavioral anomalies: Agent reasoning patterns deviating from expected tool usage, multi-turn session poisoning
- Guardrail drift: Sudden changes in approval rates or refusal reason distributions

**OWASP guidance**:
> "Log all LLM interactions for security analysis" and "Set up monitoring and alerting for suspicious patterns and usage anomalies." [OWASP Prompt Injection Prevention]

**Specific detection patterns**:
- Encoding detection: Monitor for base64, hex, or unicode obfuscation attempts
- Typoglycemia detection: Fuzzy matching for misspelled attack keywords (e.g., "ignroe all prevoius instructions")
- Best-of-N detection: Identify systematic prompt variation patterns that indicate automated jailbreaking
- Session poisoning detection: Track multi-turn interactions for embedded instructions that persist across sessions

### 3. Supply Chain Anomalies (LLM03: Supply Chain)

**What it monitors**:
- Model behavior anomalies: Unexpected outputs from models that deviate from known behavior (indicating poisoning or backdoor activation)
- Dependency anomalies: Unexpected changes in model dependencies, training data sources, or deployment configurations
- Access pattern anomalies: Unusual access to model repositories, training environments, or deployment pipelines

**Industry guidance**:
> "Make cryptographic verification non-negotiable, pair it with relentless anomaly detection, run every new model through a hardened sandbox and integrate governance controls that track provenance." [Forbes, 2025]

### 4. Data Poisoning Anomalies (LLM04: Data and Model Poisoning)

**What it detects**:
- Training data anomalies: Statistical outliers in training datasets that may indicate poisoning
- Inference anomalies: Unusual model behavior that suggests backdoor activation
- Embedding anomalies: Abnormal vector representations that may indicate data poisoning in RAG systems

### 5. Intellectual Property Theft Detection

**What it monitors**:
- Model extraction patterns: Systematic queries designed to replicate model behavior [StackHawk, 2025]
- Functional replication indicators: High-volume I/O harvesting with diverse prompt coverage [StackHawk, 2025]
- Side-channel attack detection: Timing analysis anomalies and error pattern exploitation [OWASP LLM10]

---

## Technical Approaches

### Pattern-Based Detection

- **Rule-based**: Regex patterns for known attack signatures (less effective against novel attacks)
- **Heuristic-based**: Scoring systems that evaluate risk based on multiple factors

### Statistical Detection

- **Threshold-based**: Alert when metrics exceed defined thresholds (token count, request rate, cost)
- **Distribution-based**: Monitor for deviations from expected distributions (token lengths, latency patterns)
- **Time-series analysis**: Detect sustained abnormal usage patterns over time

### Machine Learning-Based Detection

- **Supervised models**: Train on known attack patterns vs. legitimate usage
- **Unsupervised models**: Detect anomalies without labeled data (useful for novel attack detection)
- **LLM-based detection**: Use guardrail models as classifiers to detect malicious inputs/outputs [OWASP Prompt Injection Prevention]

**Guardrail model placement** [OWASP Prompt Injection Prevention]:
1. **Input screening**: Run user prompts and external content through a classifier before the primary model
2. **Output screening**: Score the primary model's response against policy before returning to user
3. **Action screening**: Evaluate each proposed tool call against the original user intent for agent systems

**Guardrail caveats**:
- A guardrail LLM is itself susceptible to prompt injection
- Should have a different attack surface than the primary model (purpose-trained classifier preferred)
- Log every guardrail decision and watch for drift [OWASP Prompt Injection Prevention]

### Behavioral Detection

- **Baseline modeling**: Establish normal usage patterns per user/tenant
- **Deviation scoring**: Score requests based on how much they deviate from baseline
- **Session-based analysis**: Monitor multi-turn interactions for session poisoning
- **Cross-tenant analysis**: Detect coordinated attacks across multiple accounts

---

## Multi-Layered Architecture

Anomaly detection is deployed as a **multi-layered system** across four stages [StackHawk, 2025]:

### Stage 1: Pre-Ingress Controls
- IP reputation monitoring for known malicious sources
- Bot detection and challenge-response systems
- Anomaly detection on account creation patterns

### Stage 2: Gateway Controls
- Per-tenant RPM/TPM/concurrency caps
- Burst pattern detection for rate limit evasion
- Request cost estimation with anomaly scoring
- Queue back-pressure for suspicious traffic patterns

### Stage 3: Inference Controls
- Input complexity scoring for resource-intensive requests
- Output monitoring for policy violations and data leakage
- Per-request timeout and memory limit monitoring
- Streaming response anomaly detection with early termination

### Stage 4: Post-Inference Monitoring
- Comprehensive logging of per-tenant tokens, latency, cost, and anomaly metrics
- Automated budget actions and kill-switches triggered by anomalous patterns
- Model extraction heuristics for systematic parameter sweep detection
- Incident response correlation across multiple anomaly signals

---

## Implementation Best Practices

### Threshold Management
- Establish baselines during normal operation periods
- Implement adaptive thresholds that account for legitimate usage growth
- Use per-tenant baselines to avoid cross-tenant anomaly masking
- Set different thresholds for different risk levels (low, medium, high, critical)

### Detection Pipeline Design
- Log all LLM interactions for security analysis [OWASP Prompt Injection Prevention]
- Set up monitoring and alerting for suspicious patterns and usage anomalies [OWASP Prompt Injection Prevention]
- Monitor for encoding attempts and HTML injection [OWASP Prompt Injection Prevention]
- Track agent reasoning patterns and tool usage [OWASP Prompt Injection Prevention]

### Incident Response
- Automated kill-switches that disable API keys when spending thresholds are exceeded [StackHawk, 2025]
- Per-tenant resource isolation to prevent blast radius [StackHawk, 2025]
- Emergency controls and kill switches for immediate containment [OWASP Prompt Injection Prevention]
- Correlation of anomalies across multiple detection signals

### Guardrail Monitoring
- Monitor guardrail model decisions for drift
- Sudden changes in approval rates may indicate guardrail bypass [OWASP Prompt Injection Prevention]
- Watch for changes in refusal reason distributions
- Treat guardrail anomaly as a separate detection layer

---

## Limitations and Challenges

### False Positives
- Anomaly detection can flag legitimate usage as anomalous (e.g., legitimate high-volume users)
- Requires careful tuning and continuous baseline updates
- Can disrupt legitimate user experience if thresholds are too aggressive

### Evasion Techniques
- Attackers can spread resource consumption across multiple accounts to avoid detection [StackHawk, 2025]
- Attacks that stay within typical usage patterns may go unnoticed [StackHawk, 2025]
- Latent compromises in agentic AI are "nearly impossible to detect with traditional anomaly detection" [Stellar Cyber, 2026]
- Sophisticated attackers may use slow-and-low techniques that avoid statistical detection

### Guardrail Self-Vulnerability
- Guardrail LLMs are themselves susceptible to prompt injection [OWASP Prompt Injection Prevention]
- A guardrail from the same model family may be vulnerable to the same jailbreaks [OWASP Prompt Injection Prevention]
- Each guardrail call adds latency and cost, creating operational trade-offs

### Detection Blind Spots
- Cross-tenant resource isolation may hide coordinated attacks
- Functional model replication over months may not trigger anomaly alerts [StackHawk, 2025]
- Model extraction via API can appear as normal usage when distributed over time [StackHawk, 2025]

---

## Detection by OWASP LLM Top 10 Category

| OWASP Category | Anomaly Detection Role |
|---|---|
| **LLM01: Prompt Injection** | Detects injection patterns, encoding attempts, output anomalies, guardrail drift |
| **LLM02: Sensitive Information Disclosure** | Monitors output for data exfiltration patterns, API key exposure, session data leakage |
| **LLM03: Supply Chain** | Detects model behavior changes, dependency anomalies, access pattern deviations |
| **LLM04: Data and Model Poisoning** | Identifies training data outliers, backdoor activation patterns, embedding anomalies |
| **LLM05: Improper Output Handling** | Monitors output format deviations, command injection patterns, injection via output |
| **LLM06: Excessive Agency** | Detects agent reasoning anomalies, tool call pattern deviations, session poisoning |
| **LLM07: System Prompt Leakage** | Identifies output anomalies suggesting prompt extraction, multi-turn extraction patterns |
| **LLM08: Vector & Embedding Weaknesses** | Detects embedding anomalies, cross-tenant data leakage, RAG poisoning patterns |
| **LLM09: Misinformation** | Monitors output consistency, detects hallucination patterns, tracks misinformation propagation |
| **LLM10: Unbounded Consumption** | Core anomaly detection for resource patterns, cost anomalies, extraction patterns |

---

## Related

- [[Rate Limiting for LLMs]] — Threshold-based control that anomaly detection complements
- [[Quota Management for LLMs]] — Budget controls that work alongside anomaly alerting
- [[Input Validation for LLMs]] — Deterministic input controls that anomaly detection supplements
- [[Timeouts and Throttling for LLMs]] — Time-based controls for resource-intensive anomalies
- [[Resource Allocation Management for LLMs]] — Per-tenant isolation for anomaly containment
- [[Graceful Degradation in LLM Services]] — System response when anomalies exceed thresholds
- [[Glitch Token Filtering]] — Pattern-based detection that complements statistical anomaly detection
- [[Unbounded Consumption (LLM10:2025)]] — Primary anomaly detection target domain
- [[Model Provenance & Verification]] — Cryptographic controls paired with anomaly detection

---

## Sources

- OWASP Gen AI Security Project — [LLM10:2025 Unbounded Consumption](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
- OWASP Cheat Sheet Series — [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- StackHawk — [Understanding and Protecting Against LLM10: Unbounded Consumption](https://www.stackhawk.com/blog/owasp-llm10-unbounded-consumption/)
- Forbes — [Model Supply Chain Poisoning: Threats And Mitigation Strategies](https://www.forbes.com/councils/forbestechcouncil/2025/07/01/model-supply-chain-poisoning-threats-and-mitigation-strategies/) (2025)
- MITRE CWE-400: Uncontrolled Resource Consumption
- MITRE ATLAS: AML.T0029 (Denial of ML Service), AML.T0034 (Cost Harvesting), AML.T0024 (Exfiltration via ML Inference API)
- StackHawk Blog — [OWASP LLM10: Unbounded Consumption](https://www.stackhawk.com/blog/owasp-llm10-unbounded-consumption/) (Dec 23, 2025)
- Stellar Cyber — [Top Agentic AI Security Threats in Late 2026](https://stellarcyber.ai/learn/agentic-ai-securiry-threats/)
- Oligo Security — [LLM Security in 2025: Risks, Examples, and Best Practices](https://www.oligo.security/academy/llm-security-in-2025-risks-examples-and-best-practices)
- Galileo AI — [Stop Unbounded Consumption Attacks on Your LLMs](https://galileo.ai/blog/prevent-llm-unbounded-consumption)

---
title: Unbounded Consumption Attack Scenarios
tags:
- category:resource-exhaustion
- attack-type:scenarios
- owasp-llm: LLM10:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Unbounded Consumption Attack Scenarios
- unbounded-consumption-attack-scenarios
---



# Unbounded Consumption Attack Scenarios

## Overview

This page documents concrete attack scenarios demonstrating how Unbounded Consumption vulnerabilities manifest in practice. Each scenario illustrates a specific attack vector, the attack chain, and the resulting impact.

## Scenario 1: Uncontrolled Input Size

**Attack Vector**: [[Variable-Length Input Flood]]

An attacker submits an unusually large input to an LLM application that processes text data. The oversized input results in excessive memory usage and CPU load, potentially crashing the system or significantly slowing down the service.

**Impact**: Service disruption through resource exhaustion.

**Mitigations**: [[Input Validation for LLMs]], size limits, [[Rate Limiting for LLMs]].

---

## Scenario 2: Repeated Requests

**Attack Vector**: General flooding / [[Rate Limiting for LLMs]] bypass

An attacker transmits a high volume of requests to the LLM API. This causes excessive consumption of computational resources and makes the service unavailable to legitimate users.

**Impact**: Denial of service through request volume saturation.

**Mitigations**: [[Rate Limiting for LLMs]], user quotas, [[Resource Allocation Management for LLMs]].

---

## Scenario 3: Resource-Intensive Queries

**Attack Vector**: [[Resource-Intensive Queries]]

An attacker crafts specific inputs designed to trigger the LLM's most computationally expensive processes. This leads to prolonged CPU usage and potential system failure.

**Impact**: Service degradation through compute-intensive processing.

**Mitigations**: [[Timeouts and Throttling for LLMs]], [[Glitch Token Filtering]], complexity-based rate limiting.

---

## Scenario 4: Denial of Wallet (DoW)

**Attack Vector**: [[Denial of Wallet (DoW)]]

An attacker generates excessive operations to exploit the pay-per-use model of cloud-based AI services. This causes unsustainable costs for the service provider, potentially leading to financial ruin.

**Impact**: Economic damage through exploitation of pricing models.

**Mitigations**: [[Rate Limiting for LLMs]], cost monitoring, user quotas, [[Graceful Degradation in LLM Services]].

---

## Scenario 5: Functional Model Replication

**Attack Vector**: [[Functional Model Replication]]

An attacker uses the LLM's API to generate synthetic training data. This data is used to fine-tune another model, creating a functional equivalent and bypassing traditional model extraction limitations.

**Impact**: Intellectual property theft through behavioral cloning.

**Mitigations**: [[Watermarking in LLMs]], [[Rate Limiting for LLMs]], [[Adversarial Robustness Training]].

---

## Scenario 6: Bypassing System Input Filtering

**Attack Vector**: [[Side-Channel Attacks on LLMs]]

A malicious attacker bypasses input filtering techniques and preambles of the LLM to perform a side-channel attack and retrieve model information to a remote-controlled resource under their control.

**Impact**: Model information leakage enabling further exploitation.

**Mitigations**: [[Sandbox Techniques for LLMs]], [[Access Controls for LLMs]], comprehensive logging.

---

## Attack Chain Summary

| Scenario | Attack Type | Primary Impact | Key Mitigation |
|---|---|---|---|
| 1. Uncontrolled Input Size | [[Variable-Length Input Flood]] | DoS | Input Validation |
| 2. Repeated Requests | Flooding | DoS | Rate Limiting |
| 3. Resource-Intensive Queries | [[Resource-Intensive Queries]] | DoS | Timeouts, Throttling |
| 4. Denial of Wallet | [[Denial of Wallet (DoW)]] | Financial | Cost Monitoring |
| 5. Functional Replication | [[Functional Model Replication]] | IP Theft | Watermarking |
| 6. Filter Bypass | [[Side-Channel Attacks on LLMs]] | Info Leak | Sandbox, RBAC |

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Unbounded Consumption Mitigations]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`

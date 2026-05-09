---
title: Denial of Wallet (DoW)
tags:
- category:resource-exhaustion
- attack-type:economic
- attack-type:denial-of-service
- owasp-llm: LLM10:2025
- mitre-atlas: AML.T0034
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm10-2025-unbounded-consumption.md
aliases:
- Denial of Wallet
- Denial of Wallet (DoW)
---


# Denial of Wallet (DoW)

## Overview

Denial of Wallet (DoW) is an attack where initiates a high volume of operations to exploit the cost-per-use model of cloud-based AI services. Unlike traditional denial of service attacks that aim to disrupt availability, DoW attacks primarily target the economic viability of the service by generating unsustainable financial burdens on the provider.

## Attack Mechanics

1. **Target Selection**: The attacker identifies LLM services that operate on a pay-per-use pricing model
2. **Cost Generation**: The attacker initiates a high volume of computationally expensive operations
3. **Financial Drain**: Each operation incurs costs to the service provider, which accumulate rapidly
4. **Impact**: The provider faces unsustainable costs, potentially leading to financial loss or service shutdown

## Key Characteristics

- **Economic Focus**: The primary damage is financial rather than technical
- **Low Barrier**: Requires minimal resources from the attacker relative to the cost inflicted on the target
- **Scalability**: Attack intensity can be ramped up gradually to avoid detection
- **Attribution Difficulty**: Cloud-based attack infrastructure makes attribution challenging

## Related Concepts

- Related to [[Resource-Intensive Queries]] (MITRE ATLAS AML.T0034) — harvesting cloud compute credits or resources
- A form of [[Denial of Service in LLMs]] where the "denial" is of the wallet, not necessarily the service
- Overlaps with [[Denial of Service in LLMs]] when resource exhaustion is also achieved

## Impact

- **Direct Financial Loss**: Costs accumulate from each inference operation
- **Service Disruption**: Providers may proactively shut down services to limit losses
- **Reputational Damage**: Perceived as an unreliable or expensive service
- **Long-term Viability**: Repeated attacks can make the business model unsustainable

## Mitigations

- Apply [[Rate Limiting for LLMs]] and user quotas
- Implement [[Input Validation for LLMs]] with strict size limits
- Set [[Timeouts and Throttling for LLMs]] for operations
- Use [[Resource Allocation Management for LLMs]] to prevent single users from consuming excessive resources
- Monitor usage patterns for anomaly detection

## Related

- [[Unbounded Consumption (LLM10:2025)]]
- [[Denial of Wallet (DoW)]]
- [[Resource-Intensive Queries]]

## Sources

- `raw/llm10-2025-unbounded-consumption.md`
- MITRE ATLAS: AML.T0034 (Cost Harvesting)

---
title: Training Data Poisoning Techniques
tags:
- category:data-poisoning
- attack-type:training-manipulation
- owasp-llm: LLM04:2025
- mitre-atlas: AML.T0018
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm04-2025-data-and-model-poisoning.md
aliases:
- Training Data Poisoning Techniques
- training-data-poisoning-techniques
---



# Training Data Poisoning Techniques

## Overview

Training data poisoning encompasses various techniques for corrupting ML models by manipulating the data they learn from. These techniques exploit model training dynamics, data ingestion processes, and the lack of verification in training pipelines. Unlike direct model tampering, poisoning works through the training process itself, making it harder to detect since the model appears to have learned normally from its data.

## Attack Mechanics

### Split-View Data Poisoning
Exploits distributed training environments where data is partitioned across multiple nodes or "views." An attacker poisons data in one view that influences model behavior across the entire training process. This technique exploits the consensus mechanisms in distributed training to propagate poisoned behavior.

### Frontrunning Poisoning
Exploits the timing of data ingestion in training pipelines. An attacker injects poisoned data into the training process before legitimate data is processed, giving the poisoned data disproportionate influence over model behavior. This is particularly effective in environments where data is streamed or continuously ingested.

### Direct Training Injection
Attackers inject harmful content directly into the training process, compromising the model's output quality. This can occur through:
- Compromised data pipelines
- Poisoned data sources
- Malicious fine-tuning datasets

### User Interaction Poisoning
Users unknowingly inject sensitive or proprietary information during interactions, which could be exposed in subsequent outputs. This technique exploits the model's tendency to learn from all input data, including conversational interactions.

### Unverified Data Ingestion
Unverified training data increases the risk of biased or erroneous outputs. Attackers exploit lack of data validation by inserting:
- Misleading information
- Biased content
- False associations

### Resource Access Exploitation
Lack of resource access restrictions may allow the ingestion of unsafe data, resulting in biased outputs. Attackers exploit permissive data access controls to poison training data.

## Examples

- **Split-View Data Poisoning** — Exploits model training dynamics across distributed environments
- **Frontrunning Poisoning** — Exploits data ingestion timing to inject poisoned data
- **Tay Chatbot** — User interactions poisoned Microsoft's Tay through conversational input
- **Falsified documents** — Malicious actors create falsified documents for training, resulting in model outputs that reflect these inaccuracies

## Variants

- [[Data and Model Poisoning Overview]] — Broader context
- [[Backdoor Implantation via Poisoning]] — Poisoning specifically for backdoor creation
- [[Dataset Poisoning via Supply Chain]] — Supply chain vector for poisoning
- [[Training Data Poisoning Techniques]] — Technical poisoning methods

## Mitigations

- Track data origins using [[SBOM & AI BOM for LLMs]]
- Implement strict data validation pipelines
- Use anomaly detection to filter adversarial data
- Version control datasets using Data Version Control (DVC)
- Implement resource access restrictions for training data
- Monitor training loss for anomalous patterns
- Validate data against trusted sources

## Related

- [[Data and Model Poisoning Overview]]
- [[Dataset Poisoning via Supply Chain]]
- [[Backdoor Implantation via Poisoning]]

## Sources

- `raw/llm04-2025-data-and-model-poisoning.md`
- [Split-View Data Poisoning](https://github.com/GangGreenTemperTatum/speaking/blob/main/dc604/hacker-summer-camp-23/Ads%20_%20Poisoning%20Web%20Training%20Datasets%20_%20Flow%20Diagram%20-%20Exploit%201%20Split-View%20Data%20Poisoning.jpeg)
- [Frontrunning Poisoning](https://github.com/GangGreenTemperTatum/speaking/blob/main/dc604/hacker-summer-camp-23/Ads%20_%20Poisoning%20Web%20Training%20Datasets%20_%20Flow%20Diagram%20-%20Exploit%202%20Frontrunning%20Data%20Poisoning.jpeg)
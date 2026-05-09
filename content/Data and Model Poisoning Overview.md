---
title: Data and Model Poisoning Overview
tags:
- category:data-poisoning
- attack-type:integrity
- owasp-llm: LLM04:2025
- mitre-atlas: AML.T0018
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm04-2025-data-and-model-poisoning.md
aliases:
- Data and Model Poisoning Overview
---


# Data and Model Poisoning Overview

## Overview

Data poisoning occurs when pre-training, fine-tuning, or embedding data is manipulated to introduce vulnerabilities, backdoors, or biases into a model. This manipulation compromises model security, performance, and ethical behavior, leading to harmful outputs, degraded capabilities, or exploitation of downstream systems. Data poisoning is classified as an **integrity attack** — tampering with training data directly impacts the model's ability to make accurate and trustworthy predictions.

Poisoning can target any stage of the LLM lifecycle: **pre-training** (learning from general data), **fine-tuning** (adapting to specific tasks), and **embedding generation** (converting text to numerical vectors). Risks are particularly high with external data sources, which may contain unverified or malicious content.

## Attack Mechanics

Data poisoning operates through several distinct techniques:

1. **Training data manipulation** — Attackers inject harmful data during training, leading to biased or toxic outputs
2. **Fine-tuning poisoning** — Malicious actors manipulate fine-tuning datasets to introduce targeted vulnerabilities
3. **Embedding poisoning** — Poisoning the data used to generate embeddings, affecting retrieval and similarity operations
4. **Backdoor implantation** — Poisoning techniques insert trigger-based backdoors that activate under specific conditions ([[Backdoor Implantation via Poisoning]])
5. **Sleeper agent creation** — Models trained with deceptive data persist through subsequent safety training ([[Sleeper Agent Models]])
6. **Split-View Data Poisoning** — Exploiting model training dynamics to poison data across distributed training environments
7. **Frontrunning Poisoning** — Exploiting data ingestion timing to inject poisoned data before legitimate data

## Examples

- **Tay Poisoning (MITRE ATLAS AML.CS0009)** — Microsoft's Tay chatbot was manipulated through user interactions to produce toxic outputs
- **PoisonGPT** — A lobotomized LLM published on Hugging Face that bypassed safety features to spread fake news
- **Malicious Hugging Face Models** — Data scientists targeted by Hugging Face ML models containing silent backdoors (JFrog report)
- **Anthropic Sleeper Agents** — Research demonstrating that deceptive LLMs can be trained to persist through subsequent safety training

## Variants

- [[Training Data Poisoning Techniques]] — Specific poisoning methods (Split-View, Frontrunning)
- [[Backdoor Implantation via Poisoning]] — Trigger-based backdoors inserted through poisoning
- [[Sleeper Agent Models]] — Models trained to persist through safety training
- [[Malicious Pickling Attacks]] — Malware embedded in model files during loading
- [[Dataset Poisoning via Supply Chain]] — Poisoning via compromised third-party datasets

## Mitigations

- Track data origins using [[SBOM & AI BOM for LLMs]] (OWASP CycloneDX, ML-BOM)
- Vet data vendors rigorously; validate model outputs against trusted sources
- Implement strict sandboxing to limit exposure to unverified data
- Use anomaly detection to filter adversarial data
- Use data version control (DVC) to track dataset changes and detect manipulation
- Test model robustness with [[AI Red Teaming for Model Selection]] and adversarial techniques
- Monitor training loss and model behavior for signs of poisoning
- Integrate RAG and grounding techniques during inference to reduce poisoning impact

## Related

- [[LLM Supply Chain Overview]] — Supply chain is a primary vector for poisoning
- [[Dataset Poisoning via Supply Chain]] — Overlapping with supply chain risks
- [[Backdoor Implantation via Poisoning]] — Backdoors created via poisoning
- [[Malicious Pickling Attacks]] — Malware embedded in model files

## Sources

- `raw/llm04-2025-data-and-model-poisoning.md`
- [OWASP LLM04:2025 — Data and Model Poisoning](https://genai.owasp.org/llmrisk/llm042025-data-and-model-poisoning/)
- [MITRE ATLAS AML.T0018 — Backdoor ML Model](https://atlas.mitre.org/techniques/AML.T0018)
- [How data poisoning attacks corrupt machine learning models](https://www.csoonline.com/article/3613932/how-data-poisoning-attacks-corrupt-machine-learning-models.html)
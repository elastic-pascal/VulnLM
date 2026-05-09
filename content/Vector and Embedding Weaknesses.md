---
title: Vector and Embedding Weaknesses
tags:
- category:llm-attack
- attack-type:embedding-weakness
- owasp-llm: LLM08:2025
- mitre-atlas: AML.T0051
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm08-2025-vector-and-embedding-weaknesses.md
aliases:
- Vector Embedding Weaknesses
- vector-and-embedding-weaknesses
---



# Vector and Embedding Weaknesses

## Overview

Vector and embedding weaknesses are a category of vulnerabilities specific to systems using **Retrieval Augmented Generation (RAG)** with Large Language Models. Weaknesses in how vectors and embeddings are generated, stored, or retrieved can be exploited to inject harmful content, manipulate model outputs, or access sensitive information.

RAG is a model adaptation technique that enhances LLM performance by combining pre-trained language models with external knowledge sources via vector mechanisms and embeddings. This dependency on vector databases introduces a distinct attack surface.

## Risk Categories

### 1. Unauthorized Access & Data Leakage

Inadequate or misaligned access controls can lead to unauthorized access to embeddings containing sensitive information. If not properly managed, the model could retrieve and disclose personal data, proprietary information, or other sensitive content.

**Key risk:** Embeddings may contain sensitive data that, when retrieved, can be disclosed to unauthorized users. See [[Access Controls for LLMs]] for access control fundamentals.

### 2. Cross-Context Information Leaks

In multi-tenant environments sharing the same vector database, there's risk of context leakage between users or queries. Data federation knowledge conflict errors can occur when data from multiple sources contradict each other. See [[Cross-Context Information Leaks]] for details.

### 3. Embedding Inversion Attacks

Attackers can exploit vulnerabilities to invert embeddings and recover significant amounts of source information, compromising data confidentiality. See [[Embedding Inversion Attacks]] for details.

### 4. Data Poisoning

Poisoning can occur intentionally by malicious actors or unintentionally through insider actions, compromised prompts, data seeding, or unverified data providers. See [[Embedding Data Poisoning in RAG]] for details. This relates to [[Data and Model Poisoning Overview]] but is specific to vector/embedding stores.

### 5. Behavior Alteration

Retrieval Augmentation can inadvertently alter the foundational model's behavior. While factual accuracy and relevance may increase, aspects like emotional intelligence or empathy can diminish. See [[Behavior Alteration via RAG]] for details.

## Related

- [[Embedding Inversion Attacks]]
- [[Cross-Context Information Leaks]]
- [[Embedding Data Poisoning in RAG]]
- [[Behavior Alteration via RAG]]
- [[Access Controls for LLMs]]
- [[Vector Embedding Mitigations]]
- [[Misinformation Mitigations]] — RAG is also used to reduce hallucinations and misinformation

## Sources

- `raw/llm08-2025-vector-and-embedding-weaknesses.md`

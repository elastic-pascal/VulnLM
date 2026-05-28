---
title: Cross-Context Information Leaks
tags:
- category/llm-attack
- attack-type/information-leakage
- sub-type:cross-context
- owasp-llm/LLM08:2025
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm08-2025-vector-and-embedding-weaknesses.md
aliases:
- Cross-Context Information Leaks
---


# Cross-Context Information Leaks

## Overview

Cross-context information leaks occur in multi-tenant RAG environments where different groups or classes of users share the same vector database. Embeddings from one group can be inadvertently retrieved in response to queries from another group's LLM, leading to sensitive data leakage.

This is a form of [[Sensitive Information Disclosure (LLM02:2025)]] specific to vector database architectures.

## Attack Mechanics

1. **Shared vector database**: Multiple tenants or user groups use the same vector store.
2. **Insufficient partitioning**: Logical or access partitioning of datasets is inadequate.
3. **Cross-tenant retrieval**: A query from one tenant retrieves embeddings belonging to another tenant.
4. **Data leakage**: Sensitive information from one group is exposed to another.

### Knowledge Conflicts
Data federation knowledge conflict errors can occur when data from multiple sources contradict each other. This can also happen when an LLM can't supersede old knowledge learned during training with new data from Retrieval Augmentation.

## Examples

### Scenario: Multi-Tenant Data Leakage
In a corporate RAG system where different departments share the same vector database, embeddings from the finance department might be inadvertently retrieved in response to queries from the marketing department's LLM. This could leak sensitive business information like financial projections, salary data, or strategic plans.

**Mitigation**: Implement a permission-aware vector database to restrict access and ensure only authorized groups can access their specific information. See [[Access Controls for LLMs]] for general access control principles.

## Variants

- **Horizontal leakage**: Data leakage between users at the same privilege level.
- **Vertical leakage**: Data leakage between users at different privilege levels (e.g., employee queries accessing executive data).
- **Temporal leakage**: Old data not properly purged continues to be retrievable.

## Mitigations

- Implement fine-grained access controls and permission-aware vector stores (see [[Vector Embedding Mitigations]]).
- Ensure strict logical and access partitioning of datasets in the vector database.
- Tag and classify data within the knowledge base to control access levels.
- Implement [[Access Controls for LLMs]] at multiple levels (data-level, output-level).
- Use separate vector stores for different security domains when possible.

## Related

- [[Vector and Embedding Weaknesses]] — Parent: vector/embedding vulnerability class
- [[Access Controls for LLMs]] — Defenses: permission-aware vector stores
- [[Sensitive Information Disclosure (LLM02:2025)]] — Related: OWASP vulnerability category
- [[Vector Embedding Mitigations]] — Defenses: embedding access controls
- [[Embedding Data Poisoning in RAG]] — Related: poisoned embeddings exacerbate cross-tenant leaks
- [[Embedding Inversion Attacks]] — Related: multi-tenant embedding inversion
- [[Behavior Alteration via RAG]] — Related: cross-context retrieval alters model behavior
- [[Excessive Permissions]] — Related: over-privileged vector database access
- [[Anomaly Detection]] — Detection: cross-tenant access patterns
- [[Indirect Prompt Injection]] — Related: injection via cross-context content retrieval

## Sources

- `raw/llm08-2025-vector-and-embedding-weaknesses.md`

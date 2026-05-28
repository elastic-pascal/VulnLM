# AI Security LLM Wiki — Master Index

> Auto-generated index of all wiki pages. Updated after every ingestion run.  
> Last updated: 2026-06-15 — Full restructure: all 89 pages indexed, orphan pages resolved, taxonomy-aligned sections.

---

## Prompt Injection (LLM01:2025)

| Page | Description |
|---|---|
| [[Prompt Injection]] | Overview of prompt injection attacks against LLMs |
| [[Direct Prompt Injection]] | Direct injection via user-controlled input |
| [[Indirect Prompt Injection]] | Indirect injection via third-party data processed by the LLM |
| [[Multimodal Prompt Injection]] | Prompt injection via images, audio, or other non-text modalities |
| [[Jailbreaking]] | Bypassing AI safety controls through role-playing, hypothetical scenarios, and adversarial prompt engineering |
| [[Prompt Injection Attack Scenarios]] | Real-world scenarios and case studies |
| [[Prompt Injection Mitigations]] | Defense strategies and mitigation techniques |
| [[Proof Pudding Attack (CVE-2019-20634)]] | Markdown parsing vulnerability enabling injection |
| [[Payload Splitting]] | Splitting malicious payloads across multiple inputs to evade detection |

## Sensitive Information Disclosure (LLM02:2025)

| Page | Description |
|---|---|
| [[Sensitive Information Disclosure (LLM02:2025)]] | Overview of sensitive data exposure in LLMs |
| [[Sensitive Data Sanitization]] | Techniques for sanitizing sensitive data in prompts and outputs |
| [[Model Inversion Attacks]] | Extracting training data through model inversion |
| [[Differential Privacy in LLMs]] | Applying differential privacy to protect training data |
| [[Access Controls for LLMs]] | Implementing access controls in LLM applications |

## Supply Chain (LLM03:2025)

| Page | Description |
|---|---|
| [[LLM Supply Chain Overview]] | Overview of LLM supply chain risks, attack vectors, and defense strategies |
| [[Compromised Pre-trained Models]] | Attacks via tampered models from repositories (e.g., Hugging Face) |
| [[Malicious LoRA and PEFT Adapters]] | Supply chain attacks using LoRA/PEFT fine-tuning adapters |
| [[Model Merge & Conversion Service Attacks]] | Exploitation of collaborative model merge and conversion services |
| [[AI Framework Dependency Compromise]] | Traditional software supply chain attacks on AI dependencies |
| [[Cloud Infrastructure Attacks on ML]] | Cloud-level attacks targeting ML infrastructure (CloudBorne, CloudJacking, LeftOvers) |
| [[On-Device LLM Supply Chain Risks]] | Supply chain risks for edge and mobile LLM deployments |
| [[Dataset Poisoning via Supply Chain]] | Poisoning attacks via compromised third-party datasets |

## Data & Model Poisoning (LLM04:2025)

| Page | Description |
|---|---|
| [[Data and Model Poisoning Overview]] | Comprehensive overview of data poisoning attacks across the LLM lifecycle |
| [[Training Data Poisoning Techniques]] | Specific poisoning methods: Split-View, Frontrunning, direct injection |
| [[Backdoor Implantation via Poisoning]] | Trigger-based backdoors inserted through data poisoning |
| [[Sleeper Agent Models]] | Models trained with deceptive behavior that persists through safety training |
| [[Malicious Pickling Attacks]] | Deserialization attacks via Python pickle exploitation |
| [[Data Poisoning Mitigations]] | Defense strategies for preventing and detecting data poisoning |

## Improper Output Handling (LLM05:2025)

| Page | Description |
|---|---|
| [[Improper Output Handling]] | Overview of improper output handling vulnerabilities in LLM applications |
| [[Command Injection via LLM Output]] | Remote code execution through LLM output passed to system shells |
| [[XSS via LLM Output]] | Cross-site scripting through unsanitized LLM-generated HTML/JS |
| [[SQL Injection via LLM]] | SQL injection via LLM-generated queries without parameterization |
| [[Path Traversal via LLM Output]] | File path traversal from unsanitized LLM output |
| [[Improper Output Handling Mitigations]] | Defense strategies and mitigation techniques |

## Excessive Agency (LLM06:2025)

| Page | Description |
|---|---|
| [[Excessive Agency (LLM06:2025)]] | Overview of excessive agency vulnerabilities in LLM agent systems |
| [[Excessive Functionality]] | Root cause: agent has access to functions not needed for intended operation |
| [[Excessive Permissions]] | Root cause: extensions have over-privileged access to downstream systems |
| [[Excessive Autonomy]] | Root cause: agent performs high-impact actions without verification |
| [[Excessive Agency Case Study — Mailbox Data Exfiltration]] | Mailbox data exfiltration scenario demonstrating the attack chain |
| [[Excessive Agency Mitigations]] | Defense strategies: least privilege, human-in-the-loop, rate limiting |

## System Prompt Leakage (LLM07:2025)

| Page | Description |
|---|---|
| [[System Prompt Leakage (LLM07:2025)]] | Overview of system prompt leakage vulnerabilities and risk categories |
| [[System Prompt Leakage Mitigations]] | Defense strategies: externalizing controls, guardrails, separation of concerns |

## Vector & Embedding Weaknesses (LLM08:2025)

| Page | Description |
|---|---|
| [[Vector and Embedding Weaknesses]] | Overview of vulnerabilities in RAG systems using vector databases and embeddings |
| [[Cross-Context Information Leaks]] | Multi-tenant data leakage and knowledge conflicts in shared vector stores |
| [[Embedding Inversion Attacks]] | Recovering source information from vector representations |
| [[Embedding Data Poisoning in RAG]] | Data poisoning attacks targeting RAG knowledge bases |
| [[Behavior Alteration via RAG]] | Unintended model behavior changes after RAG augmentation |
| [[Vector Embedding Mitigations]] | Defense strategies: access controls, validation, monitoring |

## Misinformation (LLM09:2025)

| Page | Description |
|---|---|
| [[Misinformation (LLM09:2025)]] | Overview of misinformation vulnerabilities from LLMs |
| [[Hallucination]] | LLM-generated fabricated content that appears accurate |
| [[Overreliance on LLMs]] | Excessive user trust in LLM outputs without verification |
| [[Misinformation Attack Scenarios]] | Real-world scenarios exploiting misinformation |
| [[Misinformation Mitigations]] | Defense strategies: RAG, fine-tuning, validation, training |

## Unbounded Consumption & Resource Exhaustion (LLM10:2025)

| Page | Description |
|---|---|
| [[Unbounded Consumption (LLM10:2025)]] | Overview of unbounded consumption attacks targeting LLM APIs and services |
| [[Unbounded Consumption Attack Scenarios]] | Real-world scenarios and attack chains for resource exhaustion |
| [[Continuous Input Overflow]] | Continuous input overflow techniques to exhaust context and memory limits |
| [[Variable-Length Input Flood]] | Variable-length input flooding to bypass rate limits and quota controls |
| [[Denial of Wallet (DoW)]] | Denial-of-wallet attacks targeting pay-per-token LLM services |
| [[Resource-Intensive Queries]] | Crafting resource-intensive queries to degrade service performance |
| [[Denial of Service in LLMs]] | Traditional denial-of-service techniques adapted for LLM services |
| [[Model Extraction via API]] | Extracting model parameters or functionality through API queries |
| [[Functional Model Replication]] | Replicating model behavior to bypass usage restrictions or create forks |
| [[Side-Channel Attacks on LLMs]] | Inferring model internals or inputs via timing, memory, or output patterns |

## Detection & Monitoring

| Page | Description |
|---|---|
| [[Anomaly Detection]] | Behavioral monitoring, statistical detection, and pattern-based analysis for detecting LLM abuse across all OWASP categories |
| [[Glitch Token Filtering]] | Pattern-based detection of known glitch tokens that trigger unintended model behavior |
| [[Source-Sink Analysis]] | Architectural approach to constraining attack impact from sources to sinks |

## Rate Limiting & Resource Controls

| Page | Description |
|---|---|
| [[Rate Limiting for LLMs]] | Rate limiting strategies to prevent abuse and resource exhaustion |
| [[Quota Management for LLMs]] | Budget and quota management for LLM API usage |
| [[Resource Allocation Management for LLMs]] | Dynamic resource allocation and prioritization for LLM services |
| [[Timeouts and Throttling for LLMs]] | Request timeouts and throttling to prevent DoS attacks |
| [[Unbounded Consumption Mitigations]] | Specific defenses against LLM10 resource exhaustion attacks |
| [[Graceful Degradation in LLM Services]] | Graceful service degradation under load to maintain availability |

## Input & Output Validation

| Page | Description |
|---|---|
| [[Input Validation for LLMs]] | Comprehensive input validation strategies for LLM applications |
| [[Sandbox Techniques for LLMs]] | Isolating LLM execution environments to limit blast radius |

## Provenance, Inventory & Red Teaming

| Page | Description |
|---|---|
| [[Model Provenance & Verification]] | Techniques for verifying model origin and integrity |
| [[SBOM & AI BOM for LLMs]] | Software Bill of Materials for AI systems |
| [[AI Red Teaming for Model Selection]] | Active testing of third-party models before adoption |

## Advanced Defenses

| Page | Description |
|---|---|
| [[Adversarial Robustness Training]] | Training LLMs to resist manipulation through adversarial inputs |
| [[Watermarking in LLMs]] | Output watermarking for attribution and detection of AI-generated content |

---

## Vendor Solutions & Architectural Patterns

| Page | Description |
|---|---|
| [[Vendor Model Armor]] | GCP's multi-model threat detection for injection, jailbreak, and PII |
| [[Vendor Bedrock Guardrails]] | AWS configurable safeguards with formal logic verification |
| [[Vendor Azure Prompt Shields]] | Azure's adversarial input detection and blocking API |
| [[Vendor Lakera Guard]] | Model-agnostic security layer for injection/jailbreak detection |
| [[Vendor Prisma AIRS]] | Runtime security for the agentic AI lifecycle |
| [[Vendor NeMo Guardrails]] | Open-source configurable guardrail configurations |
| [[Vendor Guardrails AI]] | Open-source Python framework for LLM validation |
| [[Vendor Imperva AI Security]] | WAF-integrated LLM security with real-time neutralization |
| [[OpenAI Safe Url Architecture]] | OpenAI's pattern for detecting sensitive data leaks via URLs |
| [[Community Security Consensus]] | Practitioner insights on production AI security tools |

---

## Metadata

- **Total wiki pages**: 89
- **Sources ingested**: 10 (`raw/llm01-2025-prompt-injection.md`, `raw/llm02-2025-sensitive-information-disclosure.md`, `raw/llm03-2025-supply-chain.md`, `raw/llm04-2025-data-and-model-poisoning.md`, `raw/llm05-2025-improper-output-handling.md`, `raw/llm06-2025-excessive-agency.md`, `raw/llm07-2025-system-prompt-leakage.md`, `raw/llm08-2025-vector-and-embedding-weaknesses.md`, `raw/llm09-2025-misinformation.md`, `raw/llm10-2025-unbounded-consumption.md`)
- **Taxonomy sections**: 14 (13 main + cross-cutting)
- **Index sections**: 14
- **Last ingestion**: 2026-06-15 (LLM10: Unbounded Consumption & Resource Exhaustion)

---

**Schema**: See `CLAUDE.md` for wiki schema and ingestion workflow.

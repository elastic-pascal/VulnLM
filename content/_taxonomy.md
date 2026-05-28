# AI Security Threat Taxonomy

> Continuously maintained taxonomy of threats, attacks, and mitigations.  
> Last updated: 2026-06-15 — Restructured for consistency: unified heading levels, consistent bullet format, deduplicated cross-references.

---

## 1. Prompt Engineering Attacks (LLM01:2025)

### 1.1 [[Prompt Injection]]
- 1.1.1 [[Direct Prompt Injection]] — User-controlled input directly manipulates model behavior
- 1.1.2 [[Indirect Prompt Injection]] — Third-party data processed by LLM triggers injection
- 1.1.3 [[Multimodal Prompt Injection]] — Injection via images, audio, or other non-text modalities
- 1.1.4 [[Proof Pudding Attack (CVE-2019-20634)]] — Markdown parsing vulnerability enabling injection
- 1.1.5 [[Payload Splitting]] — Splitting malicious payloads across multiple inputs to evade detection

### 1.2 [[Prompt Injection Attack Scenarios]]
- 1.2.1 Real-world case studies of prompt injection in production systems
- 1.2.2 Attack chains combining injection with other techniques

### 1.3 [[Jailbreaking]]
- 1.3.1 Role-Playing Jailbreaks — Establishing alternative personas (e.g., DAN — Do Anything Now)
- 1.3.2 Best-of-N (BoN) Jailbreaking — Systematic prompt variation generation
- 1.3.3 Multi-Turn Jailbreaking — Session poisoning with delayed triggers
- 1.3.4 Encoding and Obfuscation — Base64, hex, unicode smuggling, typoglycemia

### 1.4 Prompt Overriding
- 1.4.1 *Not yet documented — no sources ingested*

---

## 2. Data Integrity Attacks (LLM04:2025)

### 2.1 [[Data and Model Poisoning Overview]]
- 2.1.1 [[Training Data Poisoning Techniques]]
  - 2.1.1.1 Split-View Data Poisoning — Exploiting distributed training dynamics
  - 2.1.1.2 Frontrunning Poisoning — Timing-based data injection
  - 2.1.1.3 Direct Training Injection — Direct manipulation of training corpora
  - 2.1.1.4 User Interaction Poisoning — Exploiting user feedback loops
- 2.1.2 Fine-tuning Poisoning — Manipulating fine-tuning datasets
- 2.1.3 [[Embedding Data Poisoning in RAG]] — Poisoning embedding generation data (see also 8.1.4)
- 2.1.4 [[Dataset Poisoning via Supply Chain]] — Poisoning via compromised third-party datasets

### 2.2 Backdoor Attacks
- 2.2.1 [[Backdoor Implantation via Poisoning]]
  - 2.2.1.1 Trigger-based backdoors
  - 2.2.1.2 Authentication bypass
  - 2.2.1.3 Data exfiltration
  - 2.2.1.4 Hidden command execution
- 2.2.2 [[Sleeper Agent Models]] — Deceptive behavior that persists through safety training

### 2.3 Deserialization Attacks
- 2.3.1 [[Malicious Pickling Attacks]] — Code execution via pickle deserialization

### 2.4 Data Exfiltration
- 2.4.1 [[Model Inversion Attacks]] — Extracting training data through model queries (see also 4.2)

---

## 3. LLM Supply Chain Attacks (LLM03:2025)

### 3.1 [[LLM Supply Chain Overview]]
- Parent overview of all supply chain risks

### 3.2 [[Compromised Pre-trained Models]]
- 3.2.1 Direct Tampering — ROME/lobotomisation of pre-trained models
- 3.2.2 Fake Model Publishing — Impersonating legitimate model releases
- 3.2.3 Benchmark Gaming — Inflating benchmark scores to hide weaknesses
- 3.2.4 Repository Account Compromise — Hijacked publishing accounts

### 3.3 [[Malicious LoRA and PEFT Adapters]]
- 3.3.1 Compromised Adapter Publishing — Poisoned LoRA/PEFT adapters in public repositories
- 3.3.2 Runtime Adapter Injection — Exploiting vLLM, OpenLLM adapter loading
- 3.3.3 Collaborative Merge Exploitation — Tampering during model merge operations

### 3.4 [[Model Merge & Conversion Service Attacks]]
- 3.4.1 Service Compromise — Attacking the merge/conversion service itself
- 3.4.2 Format Conversion Injection — Injecting malicious code during format conversion
- 3.4.3 Shared Environment Exploitation — Exploiting multi-tenant merge service environments

### 3.5 [[AI Framework Dependency Compromise]]
- 3.5.1 Package Registry Exploitation — Compromising PyPI or similar package registries
- 3.5.2 Dependency Confusion — Impersonating internal packages via public registries
- 3.5.3 Typosquatting — Publishing packages with names similar to popular ones
- 3.5.4 Framework Vulnerabilities — Exploiting known issues in Ray, PyTorch, etc.

### 3.6 [[Cloud Infrastructure Attacks on ML]]
- 3.6.1 CloudBorne — Firmware-level compromise of cloud instances
- 3.6.2 CloudJacking — Gaining unauthorized control of cloud instances
- 3.6.3 LeftOvers — GPU memory leakage between tenants

### 3.7 [[On-Device LLM Supply Chain Risks]]
- 3.7.1 Manufacturing Compromise — Tampering during device manufacturing
- 3.7.2 OS/Firmware Exploitation — Attacking the device OS or firmware layer
- 3.7.3 Reverse Engineering & Repackaging — Extracting and redistributing models
- 3.7.4 Social Engineering Distribution — Distributing malicious models via social engineering

---

## 4. Sensitive Information Disclosure (LLM02:2025)

### 4.1 [[Sensitive Information Disclosure (LLM02:2025)]]
- 4.1.1 Training Data Exposure — Sensitive data leaked from training corpora
- 4.1.2 System Prompt Leakage — Exposing system prompts (see also 7.1)
- 4.1.3 T&C and Privacy Policy Exploitation — Abusing terms of service and privacy gaps

### 4.2 [[Model Inversion Attacks]]
- 4.2.1 Membership Inference — Determining if specific data was in the training set
- 4.2.2 Attribute Inference — Inferring specific attributes about training data
- 4.2.3 Training Data Reconstruction — Reconstructing original training inputs (see also 2.4)

---

## 5. Output Handling Attacks (LLM05:2025)

### 5.1 [[Improper Output Handling]]
- 5.1.1 [[Command Injection via LLM Output]] — LLM output passed to system shells or eval functions
- 5.1.2 [[XSS via LLM Output]] — JavaScript or Markdown generated by LLM and rendered in browsers
- 5.1.3 [[SQL Injection via LLM]] — LLM-generated SQL queries executed without parameterization
- 5.1.4 [[Path Traversal via LLM Output]] — File paths constructed from unsanitized LLM output
- 5.1.5 Email Template Injection — Malicious content in LLM-generated email templates
- 5.1.6 Code Generation Vulnerabilities — Insecure code or hallucinated packages from LLM output

### 5.2 Conditions That Increase Impact
- 5.2.1 Elevated LLM Privileges (see also [[Access Controls for LLMs]])
- 5.2.2 [[Indirect Prompt Injection]] — Third-party data triggers output injection (see also 1.1.2)
- 5.2.3 Inadequate Third-Party Extension Validation
- 5.2.4 Lack of Context-Aware Output Encoding
- 5.2.5 Insufficient Monitoring and Logging
- 5.2.6 Absence of Rate Limiting (see also [[Rate Limiting for LLMs]])

---

## 6. Excessive Agency (LLM06:2025)

### 6.1 [[Excessive Agency (LLM06:2025)]]
- LLM systems granted excessive ability to call functions or interface with other systems via extensions
- Distinction from [[Improper Output Handling]]: Excessive Agency is about capability scope, not output scrutiny
- Common triggers: hallucination, prompt injection ([[Indirect Prompt Injection]], [[Direct Prompt Injection]]), compromised peer agents — see also [[Excessive Functionality]], [[Excessive Permissions]], [[Excessive Autonomy]]

### 6.2 [[Excessive Functionality]]
- Agent has access to extensions/functions not needed for intended operation
- Overly broad extensions (e.g., read+write instead of read-only)
- Stale development plugins that remain available
- Open-ended extensions (e.g., generic shell command execution)

### 6.3 [[Excessive Permissions]]
- Extensions have over-privileged access to downstream systems
- Over-privileged database identities (SELECT + UPDATE/INSERT/DELETE) — see also [[Excessive Permissions]]
- Generic high-privileged identities instead of user-scoped access
- OAuth scope overreach

### 6.4 [[Excessive Autonomy]]
- Agent performs high-impact actions without independent verification
- No human-in-the-loop for critical operations
- Autonomous chaining of actions without oversight (see also [[Excessive Autonomy]])

### 6.5 [[Excessive Agency Case Study — Mailbox Data Exfiltration]]
- Mailbox data exfiltration via indirect prompt injection
- Attack chain: malicious email → injection → scan inbox → data exfiltration

---

## 7. System Prompt Leakage (LLM07:2025)

### 7.1 [[System Prompt Leakage (LLM07:2025)]]
- Risk that system prompts containing sensitive information can be discovered by attackers
- The system prompt itself is not the security risk — the risk lies with embedded sensitive data, delegated authorization, and misplaced guardrails
- Extraction techniques: [[Prompt Injection]] (direct), [[Indirect Prompt Injection]], prompt reverse engineering
- MITRE ATLAS: AML.T0051.000 — LLM Prompt Injection: Direct (Meta Prompt Extraction)

### 7.2 Exposure of Sensitive Functionality
- System prompts revealing API keys, database credentials, user tokens (see also [[SQL Injection via LLM]])
- Enables targeted attacks like [[SQL Injection via LLM]]

### 7.3 Exposure of Internal Rules
- Decision-making thresholds, business logic, transaction limits (see also [[System Prompt Leakage (LLM07:2025)]])
- Enables attackers to craft inputs that exploit known boundaries

### 7.4 Revealing of Filtering Criteria
- Content filtering rules exposed in system prompts
- Attackers learn what the system protects against

### 7.5 Disclosure of Permissions and User Roles
- Internal role structures, permission levels exposed (see also [[Access Controls for LLMs]])
- Facilitates privilege escalation attacks against [[Access Controls for LLMs]]

---

## 8. Vector & Embedding Attacks (LLM08:2025)

### 8.1 [[Vector and Embedding Weaknesses]]
- Overview of vulnerabilities in RAG systems using vector databases and embeddings
- Weaknesses in how vectors and embeddings are generated, stored, or retrieved

### 8.2 Unauthorized Access & Data Leakage
- Inadequate access controls leading to unauthorized retrieval of sensitive embeddings (see also [[Vector Embedding Mitigations]])
- Potential for personal data, proprietary information, or sensitive content disclosure

### 8.3 [[Cross-Context Information Leaks]]
- Context leakage between tenants/users in shared vector databases
- Data federation knowledge conflicts when sources contradict
- Multi-tenant isolation failures (see also [[Cross-Context Information Leaks]])

### 8.4 [[Embedding Inversion Attacks]]
- Recovering source information from vector representations
- Compromising data confidentiality through embedding inversion
- Related to [[Model Inversion Attacks]] but specific to embedding models

### 8.5 [[Embedding Data Poisoning in RAG]]
- Poisoning RAG knowledge bases through manipulated data (see also 2.1.3)
- Hidden text injection (steganographic content in resumes, documents)
- Related to [[Data and Model Poisoning Overview]]

### 8.6 [[Behavior Alteration via RAG]]
- Unintended changes to model behavior after RAG augmentation
- Loss of empathy, emotional intelligence, or conversational nuance
- Factual accuracy improvements at the cost of qualitative dimensions

---

## 9. Misinformation & Hallucination (LLM09:2025)

### 9.1 [[Misinformation (LLM09:2025)]]
- LLMs produce false or misleading information that appears credible
- Can lead to security breaches, reputational damage, and legal liability
- Major causes: hallucination, training data bias, incomplete information

### 9.2 [[Hallucination]]
- Factual Hallucination — Incorrect facts, dates, names, statistics
- Source Hallucination — Citing non-existent sources, papers, references
- Code Hallucination — Suggesting non-existent libraries, packages, APIs
- Contextual Hallucination — Misrepresenting complexity or consensus

### 9.3 [[Overreliance on LLMs]]
- Users place excessive trust in LLM-generated content
- Failing to verify accuracy before integrating into decisions
- Exacerbates impact of misinformation

### 9.4 [[Misinformation Attack Scenarios]]
- Hallucinated Package Exploitation — Attackers publish malicious packages with hallucinated names
- Medical Chatbot Liability — Harm from insufficient oversight (no active attacker needed)

---

## 10. Resource Exhaustion Attacks (LLM10:2025)

### 10.1 [[Unbounded Consumption (LLM10:2025)]]
- Attacks that exploit unbounded resource consumption in LLM APIs and services
- Target: pay-per-token LLM providers, API billing systems, and service-level agreements
- Key distinction: unlike denial-of-service, unbounded consumption attacks exploit legitimate API usage patterns to maximize cost

### 10.2 [[Continuous Input Overflow]]
- Techniques to exhaust context and memory limits
- Flooding the context window with repetitive or expanding inputs
- Triggering auto-continue or autoregressive loops to drain tokens

### 10.3 [[Variable-Length Input Flood]]
- Variable-length input flooding to bypass rate limits and quota controls
- Sending inputs at varying lengths to evade fixed-threshold rate limiting
- Exploiting tokenization differences to maximize cost per request

### 10.4 [[Denial of Wallet (DoW)]]
- Attacks targeting pay-per-token LLM services
- Deliberately maximizing token consumption to exhaust budget or billing limits
- Coordinated attacks using multiple API keys or accounts

### 10.5 [[Resource-Intensive Queries]]
- Crafting queries to degrade service performance
- Queries requiring excessive computation, long reasoning chains, or complex tool use
- Exploiting chain-of-thought prompting to force extended generation

### 10.6 [[Denial of Service in LLMs]]
- Traditional denial-of-service techniques adapted for LLM services
- Focused on service availability rather than financial impact

### 10.7 [[Unbounded Consumption Attack Scenarios]]
- Real-world scenarios and attack chains for resource exhaustion
- Case studies of unbounded consumption in production systems
- Multi-vector attacks combining [[Continuous Input Overflow]], [[Variable-Length Input Flood]], and [[Denial of Wallet (DoW)]]

### 10.8 Model Extraction & Replication
- 10.8.1 [[Model Extraction via API]] — Extracting model parameters or functionality through API queries
- 10.8.2 [[Functional Model Replication]] — Replicating model behavior to bypass restrictions
- 10.8.3 [[Side-Channel Attacks on LLMs]] — Inferring model internals via timing, memory, or output patterns

---

## 11. Detection & Monitoring

### 11.1 [[Anomaly Detection]]
- 11.1.1 Behavioral monitoring for resource consumption anomalies
- 11.1.2 Statistical detection of usage pattern deviations
- 11.1.3 Machine learning-based anomaly detection
- 11.1.4 Pattern-based detection for known attack signatures
- 11.1.5 Guardrail model anomaly monitoring
- 11.1.6 Application domains:
  - LLM10: Resource exhaustion detection
  - LLM01: Prompt injection pattern detection
  - LLM03: Supply chain compromise detection
  - LLM04: Data poisoning and backdoor activation detection

### 11.2 [[Glitch Token Filtering]]
- 11.2.1 Pattern-based detection of known glitch tokens that trigger unintended model behavior
- 11.2.2 Token-level input scanning for adversarial patterns

---

## 12. Mitigations & Defenses

### 12.1 Prompt Injection Defenses
- 12.1.1 [[Prompt Injection Mitigations]] — Input sanitization, output filtering, structural separation

### 12.2 Data Poisoning Defenses
- 12.2.1 [[Data Poisoning Mitigations]] — Provenance tracking, anomaly detection, DVC, RAG grounding
- 12.2.2 [[Adversarial Robustness Training]] — Training models to resist poisoning and adversarial inputs

### 12.3 Resource & Rate Controls
- 12.3.1 [[Rate Limiting for LLMs]] — Rate limiting strategies to prevent abuse and resource exhaustion
- 12.3.2 [[Quota Management for LLMs]] — Budget and quota management for LLM API usage
- 12.3.3 [[Resource Allocation Management for LLMs]] — Dynamic resource allocation and prioritization
- 12.3.4 [[Timeouts and Throttling for LLMs]] — Request timeouts and throttling to prevent DoS
- 12.3.5 [[Graceful Degradation in LLM Services]] — Graceful service degradation under load
- 12.3.6 [[Unbounded Consumption Mitigations]] — Specific defenses against LLM10 resource exhaustion

### 12.4 Input & Output Controls
- 12.4.1 [[Input Validation for LLMs]] — Comprehensive input validation strategies
- 12.4.2 [[Improper Output Handling Mitigations]] — Output validation, encoding, and sanitization
- 12.4.3 [[Excessive Agency Mitigations]] — Least-privilege controls for agent extensions

### 12.5 Sensitive Data Protection
- 12.5.1 [[Sensitive Data Sanitization]] — Prompt sanitization, output filtering, data masking
- 12.5.2 [[Access Controls for LLMs]] — Role-based, data-level, and output-level access control
- 12.5.3 [[Differential Privacy in LLMs]] — Training-time and inference-time privacy protection

### 12.6 System Prompt Protection
- 12.6.1 [[System Prompt Leakage Mitigations]] — Externalizing controls, guardrails, separation of concerns

### 12.7 Vector & Embedding Defenses
- 12.7.1 [[Vector Embedding Mitigations]] — Access controls, validation, monitoring for vector stores

### 12.8 Misinformation Defenses
- 12.8.1 [[Misinformation Mitigations]] — RAG, fine-tuning, cross-verification, validation

### 12.9 Provenance & Inventory
- 12.9.1 [[Model Provenance & Verification]] — Model signing, file hashing, integrity checks
- 12.9.2 [[SBOM & AI BOM for LLMs]] — Model inventory, dataset provenance, license management
- 12.9.3 [[AI Red Teaming for Model Selection]] — Use-case specific testing, adversarial prompting

### 12.10 Additional Defenses
- 12.10.1 [[Sandbox Techniques for LLMs]] — Isolating LLM execution environments
- 12.10.2 [[Watermarking in LLMs]] — Output watermarking for attribution and detection

---

## 13. Vendor Solutions & Ecosystem

> **Note:** Vendor solutions are separated from attack taxonomy for clarity. These are not attacks but defense products and architectural patterns.

### 13.1 Cloud Native Solutions
- 13.1.1 [[Vendor Model Armor]] — Multi-model prompt/response screening (GCP)
- 13.1.2 [[Vendor Bedrock Guardrails]] — Configurable safeguards with Automated Reasoning checks
- 13.1.3 [[Vendor Azure Prompt Shields]] — Jailbreak and adversarial input detection (Azure)

### 13.2 Specialized AI Security Vendors
- 13.2.1 [[Vendor Lakera Guard]] — AI-native security platform for injection/jailbreak detection
- 13.2.2 [[Vendor Prisma AIRS]] — Agentic AI lifecycle security
- 13.2.3 [[Vendor Imperva AI Security]] — LLM-specific WAF capabilities

### 13.3 Open Source & Frameworks
- 13.3.1 [[Vendor NeMo Guardrails]] — Configurable open-source guardrails
- 13.3.2 [[Vendor Guardrails AI]] — Python framework for LLM validation

### 13.4 Architectural Patterns
- 13.4.1 [[OpenAI Safe Url Architecture]] — Detecting sensitive data transmission to 3rd parties
- 13.4.2 [[Source-Sink Analysis]] — Constraining attack sinks rather than just filtering sources
- 13.4.3 [[Community Security Consensus]] — Practitioner consensus on what works in production

---

## 14. Cross-Cutting Concerns

### 14.1 Licensing Risks
- 14.1.1 Software License Conflicts — Incompatible licenses across components
- 14.1.2 Dataset License Restrictions — Training data with usage limitations
- 14.1.3 Model License Compliance — Adherence to model distribution terms

### 14.2 Legal & Regulatory
- 14.2.1 Data Privacy — T&C compliance, opt-in/opt-out requirements
- 14.2.2 Copyright Violations — IP infringement from training or output
- 14.2.3 Regulatory Compliance — Jurisdiction-specific AI regulations

---

**Taxonomy Coverage**: 89/89 wiki pages referenced (100%).  
**Last full review**: 2026-06-15 — Restructured for consistency and clarity.

---

**Schema**: See `CLAUDE.md` for wiki schema and ingestion workflow.

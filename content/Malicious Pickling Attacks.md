---
title: Malicious Pickling Attacks
tags:
- category:supply-chain
- attack-type:deserialization
- owasp-llm: LLM04:2025
- mitre-atlas: AML.T0010
created: 2025-05-02
updated: 2025-05-02
sources:
- raw/llm04-2025-data-and-model-poisoning.md
aliases:
- Malicious Pickling Attacks
- malicious-pickling-attacks
---



# Malicious Pickling Attacks

## Overview

Malicious pickling attacks exploit Python's pickle deserialization mechanism to execute arbitrary code when ML models are loaded. Since many ML frameworks use pickle for model serialization, this attack vector affects a wide range of ML systems. Attackers embed malicious code in model files that executes when the model is loaded, potentially compromising the entire system.

This is particularly dangerous because model loading is often treated as a trusted operation, and security controls rarely inspect model binary content.

## Attack Mechanics

### Pickle Deserialization Exploitation
Python's pickle module can execute arbitrary code during deserialization. Attackers craft malicious pickle files that contain:
- Code execution payloads
- Data exfiltration mechanisms
- System compromise tools
- Backdoor installation routines

### Model Repository Distribution
Malicious models are distributed through ML repositories (e.g., Hugging Face) where they appear legitimate but contain embedded malicious pickle payloads.

### Loading Time Execution
The malicious code executes when the model is loaded:
1. Model file is downloaded
2. Framework attempts to deserialize the model
3. Malicious pickle payload executes
4. System is compromised

### Detection Evasion
Malicious pickle attacks are difficult to detect because:
- Model files appear legitimate
- Standard security controls don't inspect binary content
- Loading is treated as a trusted operation
- No network indicators during loading

## Examples

- **TrailofBits Research** — Demonstrated exploitation of pickle files in ML workflows
- **Hugging Face Malicious Models** — Data scientists targeted by models with silent backdoors via pickle
- **Model Repository Attacks** — ML model repositories identified as next big supply chain attack target

## Variants

- [[Data and Model Poisoning Overview]] — Pickling as poisoning vector
- [[LLM Supply Chain Overview]] — Supply chain distribution of malicious models
- [[Malicious Pickling Attacks]] — Pickle-specific techniques

## Mitigations

- Avoid pickle for model serialization where possible
- Use safer serialization formats (JSON,safetensors, onnx)
- Implement model file integrity verification
- Scan model files for malicious content before loading
- Use [[Model Provenance & Verification]] for model files
- Implement sandboxed model loading environments
- Apply [[SBOM & AI BOM for LLMs]] to track model file origins
- Use [[AI Red Teaming for Model Selection]] to test model loading security

## Related

- [[Data and Model Poisoning Overview]]
- [[LLM Supply Chain Overview]]
- [[Malicious Pickling Attacks]]
- [[Model Provenance & Verification]]

## Sources

- `raw/llm04-2025-data-and-model-poisoning.md`
- [Never a dill moment: Exploiting machine learning pickle files](https://blog.trailofbits.com/2021/03/15/never-a-dill-moment-exploiting-machine-learning-pickle-files/)
- [ML Model Repositories: The Next Big Supply Chain Attack Target](https://www.darkreading.com/cloud-security/ml-model-repositories-next-big-supply-chain-attack-target)
---
title: Path Traversal via LLM Output
tags:
- category/llm-attack
- attack-type/path-traversal
- owasp-llm/LLM05:2025
- mitre-atlas/T1190
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm05-2025-improper-output-handling.md
aliases:
- Path Traversal via LLM Output
- path-traversal-via-llm-output
---



# Path Traversal via LLM Output

## Overview

Path traversal via LLM output occurs when LLM output is used to construct file paths without proper sanitization, potentially resulting in path traversal vulnerabilities that allow attackers to access or manipulate files outside the intended directory.

## Attack Mechanics

1. An application uses LLM-generated output to determine file paths (e.g., for document retrieval, file downloads, or template selection).
2. An attacker crafts a prompt that causes the LLM to generate a path containing traversal sequences (e.g., `../../etc/passwd`).
3. The application constructs a file path using the unsanitized LLM output.
4. The application accesses or serves the file outside the intended directory.

## Impact

- **Unauthorized file access** — Reading sensitive system files
- **Data exfiltration** — Extracting files outside the application's scope
- **Configuration file exposure** — Reading `.env`, database credentials, etc.
- **Further exploitation** — Leveraging exposed files for additional attacks

## Related Techniques

- [[Improper Output Handling]] — The parent vulnerability category
- [[Indirect Prompt Injection]] — Can be combined to traverse paths via third-party data
- [[Input Validation for LLMs]] — Related: validate LLM output before path construction
- [[Access Controls for LLMs]] — Related: restrict file system access scope
- [[Sensitive Data Sanitization]] — Related: prevent exposure of sensitive files
- [[Command Injection via LLM Output]] — Related: injection via shell command execution
- [[XSS via LLM Output]] — Related: injection via rendered HTML output
- [[Anomaly Detection]] — Related: detect unusual file access patterns

## Mitigations

See [[Improper Output Handling Mitigations]] for comprehensive defense strategies. Also see:

- [[Input Validation for LLMs]] — Validate and sanitize all LLM-generated paths
- [[Anomaly Detection]] — Monitor for unusual file access patterns

- Treat the model as any other untrusted user
- Validate and sanitize all file paths derived from LLM output
- Use allowlists for permissible file paths and directories
- Implement proper input validation on responses coming from the model to backend functions

## Sources

- `raw/llm05-2025-improper-output-handling.md`

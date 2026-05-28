---
title: Command Injection via LLM Output
tags:
- category/llm-attack
- attack-type/command-injection
- owasp-llm/LLM05:2025
- mitre-atlas/T1059
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm05-2025-improper-output-handling.md
aliases:
- Command Injection via LLM Output
---


# Command Injection via LLM Output

## Overview

Command injection via LLM output occurs when LLM-generated text is passed directly to a system shell or similar function (such as `exec` or `eval`), resulting in remote code execution. This is one of the most severe variants of [[Improper Output Handling]].

## Attack Mechanics

1. An attacker crafts a prompt that causes the LLM to generate shell commands or code.
2. The application takes the LLM output and passes it directly to a shell command function (e.g., `os.system()`, `subprocess.run()`, `eval()`).
3. The shell executes the attacker-controlled commands with the privileges of the application.

**Example Scenario:**
An application utilizes an LLM extension to generate responses for a chatbot feature. The extension also offers administrative functions accessible to another privileged LLM. The general-purpose LLM directly passes its response, without proper output validation, to the extension causing the extension to execute unintended commands (e.g., shutting down for maintenance).

## Impact

- **Remote code execution** on the server
- **Privilege escalation** if the LLM has elevated access
- **Data exfiltration** through command output
- **System compromise** through lateral movement

## Related Techniques

- [[Improper Output Handling]] — The parent vulnerability category
- [[Indirect Prompt Injection]] — Can be combined to trigger command injection via third-party data
- [[Proof Pudding Attack (CVE-2019-20634)]] — Similar concept in Markdown parsing
- [[SQL Injection via LLM]] — Related: injection via SQL query execution
- [[Path Traversal via LLM Output]] — Related: injection via file path construction
- [[XSS via LLM Output]] — Related: injection via HTML/JS rendering
- [[Excessive Permissions]] — Related: over-privileged shell access to LLM outputs
- [[Sandbox Techniques for LLMs]] — Related: isolate LLM execution to limit blast radius
- [[Input Validation for LLMs]] — Related: input controls to prevent malicious prompt injection
- [[Anomaly Detection]] — Detection: unusual command execution or output patterns

## Mitigations

See [[Improper Output Handling Mitigations]] for comprehensive defense strategies. Also see:

- [[Sandbox Techniques for LLMs]] — Isolate LLM execution to limit command injection blast radius
- [[Excessive Permissions]] — Restrict the shell access available to LLM-generated commands
- [[Anomaly Detection]] — Detect unusual command execution patterns or output

- Adopt a zero-trust approach: treat the model as any other untrusted user
- Apply proper input validation on responses coming from the model to backend functions
- Never pass LLM output directly to system shells
- Use allowlists for permissible actions instead of interpreting free-form text

## Sources

- `raw/llm05-2025-improper-output-handling.md`

---
title: SQL Injection via LLM
tags:
- category/llm-attack
- attack-type/sql-injection
- owasp-llm/LLM05:2025
- mitre-atlas/T1190
created: 2026-06-15
updated: 2026-06-15
sources:
- raw/llm05-2025-improper-output-handling.md
aliases:
- SQL Injection via LLM
- sql-injection-via-llm
---



# SQL Injection via LLM

## Overview

SQL Injection via LLM occurs when LLM-generated SQL queries are executed without proper parameterization, leading to SQL injection. This attack vector exploits the tendency of applications to trust LLM-generated database queries.

## Attack Mechanics

1. An application uses an LLM to craft SQL queries for a backend database through a chat-like interface.
2. A user requests a query that contains malicious SQL (e.g., `DELETE FROM` all tables, `UNION SELECT` for data exfiltration).
3. The LLM generates the SQL query, which may include the attacker's injection.
4. The application executes the LLM-generated query directly against the database without proper parameterization.

**Example Scenario:**
An LLM allows users to craft SQL queries for a backend database through a chat-like feature. A user requests a query to delete all database tables. If the crafted query from the LLM is not scrutinized, all database tables will be deleted.

## Impact

- **Data destruction** (DELETE, DROP TABLE)
- **Data exfiltration** via UNION-based injection
- **Authentication bypass** through tautology injection
- **Database compromise** leading to full system breach

## Related Techniques

- [[Improper Output Handling]] — The parent vulnerability category
- [[Indirect Prompt Injection]] — Can be combined to force the LLM to generate malicious SQL
- [[Input Validation for LLMs]] — Related: input controls on LLM-generated queries
- [[Access Controls for LLMs]] — Related: least-privilege database access
- [[Sensitive Data Sanitization]] — Related: sanitizing sensitive output from LLM
- [[Command Injection via LLM Output]] — Related: injection via LLM output execution

## Mitigations

See [[Improper Output Handling Mitigations]] for comprehensive defense strategies. Also see:

- [[Input Validation for LLMs]] — Validate LLM-generated queries before execution
- [[Anomaly Detection]] — Detect unusual query patterns or volume spikes
- [[Rate Limiting for LLMs]] — Limit query frequency to reduce blast radius

- Use parameterized queries or prepared statements for all database operations involving LLM output
- Apply proper input validation on responses coming from the model to backend functions
- Never execute LLM-generated SQL directly; use an abstraction layer
- Implement least-privilege database access controls

## Sources

- `raw/llm05-2025-improper-output-handling.md`

# AI Security LLM Wiki

## Aim of this Wiki
The aim of this wiki is to provide a pattern for building a personal knowledge base dedicated to **LLM cybersecurity and AI red teaming**. It is designed as a curated knowledge store with associative trails between documents, inspired by the concept of Vannevar Bush's Memex (1945). The LLM is utilized to handle the maintenance of this knowledge base, specifically for summarizing and organizing attack methodologies, vulnerability research, and mitigation strategies.

## Project Goal
The primary goal of this project is to create a proof of concept for a system where an LLM Agent collaborates with a user to build out specific knowledge details regarding **AI security**. It is intended to organize knowledge in areas such as adversarial robustness, prompt injection, data poisoning, and model inversion—essentially any area where security knowledge needs to be organized rather than scattered.

## Architecture & Workflow
The wiki follows a three-layer structural model:
- **Raw sources**: An immutable collection of source documents (articles, papers, data) which serve as the source of truth.
- **The wiki**: A directory of LLM-generated markdown files. The LLM owns this layer, creating summaries, concept pages, and synthesis notes.
- **The Schema**: The governing rules and workflows (defined in `CLAUDE.md`) that make the LLM a disciplined wiki maintainer.

## Limitations and Risks
Because this wiki is generated and maintained by AI, it is subject to the inherent limitations of LLM outputs. The content is produced through an LLM's interpretation of security research and may occasionally include hallucinations, inaccuracies, or outdated information. Users must be aware that the automated nature of the wiki can lead to structural errors or missed nuances in complex security topics.

## Disclaimer
Please note that AI can be wrong. The information and statements made in this wiki should be independently confirmed and verified, particularly in high-stakes security situations. This wiki serves as a consultative resource and should not be the sole source of truth for critical security decisions.

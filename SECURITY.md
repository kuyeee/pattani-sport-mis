# Security Policy

## Supported versions

The project is pre-release and has no supported production version. Security reports about repository content, specifications, prototypes, or future implementations are still welcome.

## Reporting a vulnerability

**Do not report a serious vulnerability through a public GitHub issue, discussion, pull request, or comment.**

Use GitHub Private Vulnerability Reporting for this repository when it is available. Repository maintainers must enable **Private vulnerability reporting** in the repository Security settings if it is not already enabled. Until a private reporting channel is confirmed, do not publish exploit details; contact a maintainer through an already established private organizational channel and provide only enough non-sensitive context to arrange secure disclosure.

Examples that must not be reported publicly include:

- authentication or authorization bypass;
- cross-club or cross-organization data leakage;
- exposure of PII or secrets;
- SQL injection or remote code execution;
- QR credential forgery;
- privilege escalation; and
- a weakness that permits audit-log, official-result, or released-evidence-package tampering.

Public issues are appropriate for non-confidential hardening suggestions that do not disclose a practical exploit, sensitive configuration, production data, or a path that would enable abuse. When uncertain, use private reporting.

## What to include privately

- affected component and revision;
- security impact and affected data classes;
- minimal reproduction conditions, without real PII;
- whether exploitation is known or suspected;
- suggested mitigation, if known; and
- safe contact details for follow-up.

Do not test against a production system, access data that is not yours, persist access, degrade service, or publish a proof of concept before maintainers have addressed the risk.

## Response expectations

Maintainers should acknowledge a private report, classify severity, preserve confidentiality, define a remediation owner, add regression coverage, and arrange re-review. Disclosure timing must be coordinated with the reporter and affected operators.

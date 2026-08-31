# Governance

## Purpose

This document defines how public collaboration and technical decisions are managed while Pattani Sport MIS is developed as an independent greenfield system.

## Roles

- **Maintainers** steward repository settings, scope, releases, access, and final merge decisions.
- **Contributors** propose code, documentation, tests, research, or remediation.
- **Independent reviewers** evaluate a bounded scope and record evidence-based findings without needing to implement changes.
- **Domain reviewers** validate sports-management and criterion/evidence meaning; they do not replace security, privacy, or engineering review.

A person may hold more than one role, but critical reviews should be performed by someone other than the primary author whenever practicable.

## Decision making

Routine, reversible changes are decided through pull-request review. Durable choices that change system boundaries, canonical ownership, security posture, data retention, public projections, or criterion/evidence semantics require an architecture decision record in `docs/decisions/`.

Maintainers decide by documented consensus when possible. If consensus is not reached, the responsible maintainer records the decision, alternatives, evidence, dissent, and conditions for reconsideration.

## Merge and review

- Every change must be traceable to a pull request once repository rules are enabled.
- The author must complete the impact checklist and identify required reviewers.
- Critical security and data-integrity changes require independent review, except narrowly scoped emergency remediation with mandatory post-merge review.
- Audit findings remain open until remediation is verified or residual risk is explicitly accepted by a maintainer with rationale.

## Public data boundary

The repository contains specifications, code, and synthetic fixtures only. It must never be used as a record store for real members, athletes, staff, clubs, financial cases, welfare cases, credentials, or production logs. GitHub Actions may support repository checks but must not run MIS business processes.

## Conflicts and conduct

Reviewers disclose conflicts that could affect independence. Harassment, intimidation, disclosure of private data, and public release of attack-enabling security details are not acceptable. Maintainers may restrict participation to protect contributors or system safety.

## Amendments

Governance changes require a public pull request, a stated rationale, and maintainer approval. Changes that reduce an existing security, privacy, or review safeguard require explicit independent review.

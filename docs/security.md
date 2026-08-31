# Security Architecture Baseline

This document states required security properties. The systematic threat inventory is in [threat-model.md](threat-model.md).

## Security objectives

- Prevent unauthorized cross-person and cross-organization access.
- Preserve integrity of identity resolutions, official results, audit events, readiness mappings, management reports, and released evidence packages.
- Protect PII, authentication material, and QR credentials from disclosure.
- Make privileged and integrity-relevant actions attributable and reviewable.
- Fail safely under malformed imports, replay, concurrency, and partial outages.

## Authentication and sessions

M0.2 proposes a provider-neutral account/session adapter using Laravel's authentication/session boundary. First-party credentials and OIDC remain options; no provider is selected without hosting and identity requirements. The detailed proposal, MFA/recovery/session rules, and open gates are in [ADR-0007](decisions/0007-authentication-and-authorization.md) and [authentication-authorization.md](authentication-authorization.md). The decision remains `Proposed` pending independent review and implementation evidence.

Any design must support strong credential handling, privileged multi-factor authentication, short-lived sessions appropriate to risk, revocation, session rotation after privilege changes, secure cookie/token storage, rate limiting, and safe recovery. Authentication credentials and raw recovery or QR tokens must never appear in logs.

## Authorization

Authorization is enforced by trusted application services for every operation and object. Required inputs include actor, action, target, organization scope, record state, and field policy. User-interface hiding is not a control. Stable object identifiers do not grant access.

RBAC may express job functions, but organization scope, ownership, record state, and field restrictions require additional policy checks. Privilege changes and exceptional access are audited.

## Input, imports, and APIs

- Allowlist writable fields to prevent mass assignment.
- Parameterize database operations and encode output for its context.
- Validate content, size, structure, type, row count, and archive behavior before importing files.
- Stage imports outside canonical tables; produce item-level results and reconcile before promotion.
- Use idempotency keys and bounded transactions for retryable bulk operations.
- Apply rate, concurrency, and resource limits at untrusted boundaries.

## Data protection

Use transport protection and appropriate encryption or tokenization for stored sensitive data. Keys and secrets belong in an approved secret manager, not this repository or application configuration committed to Git. Backups inherit the highest classification of their contents and require access, retention, restore, and destruction controls.

## QR credentials

QR payloads must use high-entropy, short-lived or purpose-limited opaque values; contain no PII; be verified server-side; support revocation; and record replay/duplicate outcomes. Store only a safe verifier where possible. Offline design requires signed, time-bounded authorization and explicit reconciliation; it must not treat a copied image as identity proof.

## Integrity and audit

Official results, identity merges, permission changes, import promotion, criterion/evidence mapping changes, and package release/supersession require attributable state transitions. Audit events are append-oriented, access-controlled, time-synchronized, monitored, and protected from application-admin alteration where feasible.

Released evidence packages record content identity, criterion/requirement/source versions, disclosed fields, gaps, recipient/purpose and release authority. A new package or attributable correction/redaction notice supersedes rather than silently rewrites release history. A complete package is not a passed criterion or assessment verdict.

## Logging and monitoring

Logs minimize PII and exclude secrets/raw tokens. Security monitoring should identify repeated authorization failures, cross-scope attempts, suspicious imports, scan replay, privilege changes, unusual exports, and integrity verification failure. Monitoring design must itself respect privacy and retention policy.

## Secure change process

Threat modeling, permissions regression tests, data-quality tests, dependency review, migration safety, and independent review are proportionate to change risk. Follow `SECURITY.md` for confidential disclosure.

# Threat Model

## Method and scope

This model uses asset, actor, trust-boundary, and abuse-case analysis informed by STRIDE. It is a design baseline: likelihood and residual risk must be revisited when technology, deployment, data volume, and controls are known. It describes defensive test objectives without production exploit instructions.

Likelihood is `Low`, `Medium`, or `High`; impact is described qualitatively. Security-sensitive implementation details belong in private review.

## Assets

- Person registry
- Membership data
- Athlete records
- Club records
- Training records
- Competition results
- Governance records
- Funding records
- Welfare records
- SAT interaction data
- Audit logs
- QR credentials
- Authentication credentials

Protect criterion-source editions, local readiness mappings, management-report definitions, and released evidence manifests. Evidence preparation does not imply assessment compliance or an internal scoring/close engine; see [assessment-readiness.md](assessment-readiness.md).

## Actors

- Public user
- Member
- Athlete
- Club data entry
- Club manager
- Coach
- Association staff
- Verifier
- Finance officer
- Association admin
- Auditor
- System process
- Malicious external actor
- Compromised authenticated account

An actor label does not imply a permission. Authorization depends on action, object, organization, record state, and field policy.

## Trust boundaries

| Boundary | Untrusted or less-trusted input | Required control themes |
| --- | --- | --- |
| Public browser to application | Requests, identifiers, content, files, session material | Authentication, authorization, validation, rate limits, secure sessions |
| Club account to association data | Organization-scoped reads/writes | Server-side scope checks, field policy, audit, negative tests |
| Scanner device to QR service | Token presentation, device time/state, offline queue | Device/operator authority, expiry, replay detection, revocation, reconciliation |
| Import file to canonical database | File bytes, rows, formulas, archives, identifiers | Staging, type/size limits, parsing isolation, validation, idempotency, approval |
| Application to database | Queries, transactions, migration identities | Least privilege, parameterization, constraints, protected credentials, logging |
| Operational MIS to readiness reports/evidence packages | Facts, document links, criterion editions, local mappings and populations | Read-only source contracts, scope/field/purpose checks, source revisions, visible gaps, recipient-authorized export |
| MIS API to public website | Projected records and media | Explicit allowlist, minimization, caching rules, publication approval |

## Threat register

| Threat | Affected asset | Attack path | Impact | Likelihood | Mitigation | Residual risk | Required test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Unauthorized access | All internal assets | An unauthenticated or wrongly authenticated request reaches a protected operation. | Disclosure, mutation, or unavailable records; loss of trust. | High | Deny by default; centralized server-side policy; strong authentication; explicit public routes; security logging. | Misconfiguration or forgotten route remains possible. | Enumerate protected operations and verify anonymous/invalid sessions are denied without data leakage. |
| Cross-club data exposure | Person registry, membership, athlete, club, training, competition, welfare, funding | A valid club account requests or modifies another organization's object or export. | Material privacy breach and unauthorized operational change. | High | Carry organization scope in policy; constrain queries; field policy; association-wide role separated; audit. | Incorrect ownership mapping or indirect relation may bypass a simple filter. | Permission regression matrix covering direct IDs, lists, search, bulk actions, exports, and nested resources across two synthetic clubs. |
| Privilege escalation | Authentication credentials, governance records, all restricted data | A lower role changes role/organization state or invokes an administrative transition. | Broad unauthorized control and data exposure. | Medium | Separate privilege administration; step-up/MFA; transition allowlists; maker-checker approval; audit and alerting. | Compromised authorized administrator can still abuse valid powers. | Verify every role-change path, stale session behavior, approval separation, and prohibited self-elevation. |
| Mass assignment | Person, membership, official results, governance, funding, welfare | Client supplies sensitive fields not intended by the write contract. | Bypass of approval, scope, verification, or ownership rules. | Medium | Allowlist request fields; separate command objects; server-owned state; reject unknown sensitive properties. | New fields may be exposed by careless binding. | Submit synthetic extra fields for owner, role, verification, score, and scope; assert rejection and unchanged state. |
| IDOR | All object-addressable assets | A caller replaces an opaque identifier with another valid identifier. | Cross-record disclosure or mutation. | High | Object-level authorization on every read/write; non-sequential IDs as defense in depth; scoped repository methods. | Policy omission on a secondary endpoint. | Negative tests swap identifiers across users, clubs, lifecycle states, attachments, and exports. |
| Injection | Database, application process, audit logs, public projections | Untrusted text or structured input is interpreted as a query, command, template, or active output. | Data disclosure/tampering, service compromise, or downstream abuse. | Medium | Parameterized queries; contextual output encoding; safe parsers; no shell construction; validation; least privilege. | Third-party parser or uncommon sink may remain vulnerable. | Automated injection-oriented unit/integration tests at each parser and sink using harmless sentinel payloads. |
| Malicious file import | Person registry, membership, athlete, training, competition, application availability | Crafted size, structure, type, formula, archive, or row content crosses the import boundary. | Parser compromise, resource exhaustion, corrupted or misleading canonical data. | High | Quarantine/stage; file and decompression limits; safe library; formula neutralization; row validation; no direct promotion. | Novel parser flaws and complex semantic abuse. | Test malformed/truncated/oversized synthetic files, formula-like cells, duplicate rows, partial failure, and atomic promotion. |
| Duplicate identity abuse | Person registry, membership, athlete records, funding/welfare eligibility | A person is intentionally or accidentally registered more than once to gain access, eligibility, or double counting. | Incorrect entitlements, privacy confusion, and misleading management totals/evidence coverage. | High | Candidate detection; evidence-based human resolution; no silent merge; reversible decisions; uniqueness on strong scoped attributes. | Sparse or changing identity evidence creates ambiguity. | Synthetic near-match, transliteration, changed-contact, and deliberate duplicate cases; verify block/review/merge history behavior. |
| QR copying | QR credentials, registration, check-in facts | A valid visual credential is copied and presented by another person/device. | False attendance or unauthorized entry. | High | No PII in payload; high entropy; short purpose/expiry; server state; optional human verification; device/operator audit. | A copied credential can be used before the legitimate holder if identity is not checked. | Present the same synthetic credential from separate authorized scanners/users and verify policy outcome and audit evidence. |
| QR replay | QR credentials, check-in facts | A previously accepted token is submitted again, including after revocation or expiry. | Duplicate attendance and unreliable operational records/evidence. | High | Idempotent check-in; replay state; expiry/revocation; nonce or server decision as appropriate; reconciliation. | Offline concurrency delays global replay knowledge. | Test repeated, concurrent, expired, revoked, and offline-then-online presentations with deterministic dispositions. |
| Credential theft | Authentication credentials, QR credentials, all accessible records | Session, password, recovery material, or raw token is exposed through device, transport, logs, or support workflow. | Account takeover or fraudulent check-in. | Medium | Secure transport/storage; MFA for privileged roles; rotation/revocation; log redaction; session/device controls; user notification. | Endpoint compromise and social engineering remain. | Verify tokens never appear in logs/errors/analytics, session rotation works, and revocation terminates access. |
| Data tampering | Membership, athlete, training, governance, funding, welfare records | Authorized or compromised actor alters facts outside valid transitions or bypasses constraints. | Operational harm, fraud, and loss of historical reliability. | Medium | Database constraints; explicit transitions; optimistic concurrency; approvals; revisions; append-oriented audit. | Authorized collusion or compromised privileged service. | Attempt invalid transitions, concurrent writes, direct relationship violations, and unapproved corrections; verify rejection/audit. |
| Official-result tampering | Competition results, SAT interaction data | A result is created, replaced, or verified without valid competition authority/evidence. | False public record, eligibility, sporting ranking, and supporting evidence. | Medium | Separate entry/result/verification; verifier permission; immutable revisions; evidence reference; maker-checker for material correction. | Authorized verifier error or collusion. | Test unverified competition, unauthorized verifier, post-publication correction, revision history, and affected report/evidence refresh. |
| Audit-log tampering | Audit logs | Application or administrator deletes, rewrites, suppresses, or floods integrity evidence. | Actions become deniable and incident and released evidence unreliable. | Medium | Append-oriented restricted sink; separate write/read/admin duties; integrity chaining/export; monitoring; bounded safe metadata. | Infrastructure administrator or logging outage can affect evidence. | Verify application roles cannot update/delete events, missing-write alarms fire, ordering/integrity checks detect alteration, and overload is bounded. |
| Evidence-package manipulation | Source references, package manifests, criterion/requirement editions | Evidence content or versions are substituted during export or silently changed after release. | Misleading disclosure and loss of historical authenticity; not an MIS assessment verdict. | Medium | Versioned source manifest; content identities; authorization at export; explicit gaps; stable release history and superseding corrections only. | Privileged collusion or flawed canonicalization remains possible. | Alter a synthetic source/version/manifest item and detect mismatch; verify recipient scope, correction notice and supersession history. |
| Misleading readiness status | Criterion mappings, completeness findings and management reports | An obsolete mapping, hidden missing population, or linked document is represented as criterion compliance. | Staff rely on false readiness and cannot substantiate evidence; source data may be distorted to improve appearances. | Medium | Versioned mapping/source population; visible gaps and exclusions; owned source correction; no score/verdict state; no inference from evidence presence to compliance. | Incorrect interpretation of a real criterion remains possible. | Synthetic wrong-edition, stale-link, missing-document, inaccessible-source and duplicate-count cases; assert gaps stay visible and no pass/certification is produced. |
| PII leakage | Person, membership, athlete, club, funding, welfare, logs, exports | Sensitive fields reach public API, repository, logs, error messages, exports, or an overbroad role. | Privacy harm, legal exposure, discrimination, and loss of trust. | High | Data classification; minimization; explicit public schemas; field permissions; safe errors/logging; export controls; repository scan. | Inference from combinations or free text remains. | Contract tests assert public/role field allowlists; scan fixtures/logs/errors/exports; test small-group and historical inference cases. |
| Secret leakage | Authentication credentials, database/service credentials, signing keys | Secret is committed, logged, returned in an error, embedded in a client, or retained in an artifact. | Service compromise and lateral access. | Medium | Secret manager; no client secrets; ignore/policy scans; redaction; rotation playbook; least-privilege scoped credentials. | Copies may persist in history or third-party systems. | Repository and build-artifact secret scan; redaction tests; synthetic rotation/revocation exercise. |
| Denial of service | Application, database, imports, public API, scanner service | Excessive requests, expensive queries, large imports, contention, or retry storms exhaust resources. | Staff cannot register, verify, check in, or prepare required records/evidence. | Medium | Rate/resource limits; pagination; bounded batches; backpressure; timeouts; indexes; queues where appropriate; graceful degradation. | Distributed traffic or dependency outage can exceed capacity. | Load and abuse tests for search, export, import, scan bursts, slow dependencies, retries, and recovery without duplicate effects. |

## Review and maintenance

Every feature review must identify affected assets, actors, and boundaries; add or refine threats; define owners and tests; and record accepted residual risk. Identity, authorization, imports, QR, official results, finance/welfare, public projections, audit, and released evidence packages require independent threat-model consideration before merge.

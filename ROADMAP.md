# Roadmap

This roadmap describes sequencing, not a delivery promise. Each phase requires separate authorization and review.

## Product boundary

The user-confirmed direction is [assessment-ready association management](docs/assessment-readiness.md): criteria inform everyday work, evidence capture, gap visibility and reports. This roadmap does not authorize assessment scoring, verdicts, certification or an assessor portal. See [ADR-0009](docs/decisions/0009-assessment-ready-management-scope.md).

## Phase 0 — Public audit and contribution baseline

- governance and contributor workflow;
- architecture, domain, privacy, and security specifications;
- central audit matrix and audit process;
- threat model and data-quality assurance framework;
- public repository safety checks;
- issue, finding, and pull-request templates; and
- initial independent audit issues.

Exit criteria: baseline documents exist, safety checks pass, public review is invited, and repository security settings are confirmed.

## M0.1 — Technical Foundation

M0.1 establishes reviewed technical decisions and implementation guardrails before any domain feature begins:

- technology decision;
- database decision;
- module boundaries;
- canonical core specification;
- security baseline;
- testing strategy;
- migration strategy; and
- local development specification.

The application and database choices remain proposed until hosting constraints, maintainer capability, representative synthetic spikes, and independent review provide sufficient evidence. M0.1 does not include a framework scaffold, database migration, or domain implementation.

### Definition of Done

- [ ] Technical decisions reviewed.
- [ ] No Critical audit finding remains unresolved in the M0.1 scope.
- [ ] Database and application ADRs accepted.
- [ ] Canonical core approved.
- [ ] Test strategy approved.
- [ ] Development setup is reproducible from a clean checkout using synthetic data only.

## M0.2 — Technology & Runtime Decision (current proposal)

M0.2 narrows the review target without authorizing implementation:

- Laravel 13 on PHP 8.5 with a server-rendered, progressively enhanced interface;
- PostgreSQL 18 as the canonical database;
- a provider-neutral Linux OCI process and deployment contract;
- Laravel migrations under an expand-to-contract and forward-recovery policy;
- a provider-neutral account boundary (provider selection deferred), privileged MFA, server sessions, and contextual deny-by-default authorization; and
- a Composer-led PHPUnit/PostgreSQL/static/security/browser test architecture.

See [the M0.2 decision map](docs/technology-runtime.md) and ADRs 0003–0008. All decisions are `Proposed` pending hosting evidence, representative synthetic spikes, and independent review. M0.2 contains no framework scaffold, schema migration, production infrastructure, or domain feature.

### Definition of Done

- [x] Proposed application, database, runtime, migration, identity/authorization, and test decisions are documented with alternatives and consequences.
- [x] Explicit version/support, source-of-truth, isolation, recovery, and no-feature boundaries are documented.
- [ ] Hosting inventory and named operational ownership are reviewed.
- [ ] Clean locked setup and canonical tests pass twice on each supported contributor path.
- [ ] Synthetic runtime/database/migration/authorization/recovery spike evidence is attached.
- [ ] Required independent-review decisions are recorded and all Critical findings in scope are resolved and verified.
- [ ] ADRs 0003–0008 are accepted by authorized maintainers.

## Future phases (not authorized in this change)

1. **Canonical registry foundation:** person, organization, affiliation, identity resolution, and authorization contracts.
2. **Membership and athlete operations:** effective-dated membership and sport participation.
3. **Training and competition operations:** verified participation, official results, and operational workflows.
4. **Registration and QR controls:** revocable credentials, check-in integrity, and offline reconciliation.
5. **Finance and welfare governance:** controlled records, approvals, and privacy-sensitive workflows.
6. **Evidence readiness and reporting:** versioned criterion references mapped to operational work, missing-evidence visibility, management summaries and traceable recipient-scoped evidence packages; no scores or assessment verdicts.
7. **Public projections:** privacy-reviewed publication contracts derived from canonical data.

No future feature should begin solely because it appears here. The relevant scope, source authority, risks, acceptance criteria, and independent-review needs must first be approved.

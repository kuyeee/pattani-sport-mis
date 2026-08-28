# Roadmap

This roadmap describes sequencing, not a delivery promise. Each phase requires separate authorization and review.

## Phase 0 — Public audit and contribution baseline (current)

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

## Future phases (not authorized in this change)

1. **Canonical registry foundation:** person, organization, affiliation, identity resolution, and authorization contracts.
2. **Membership and athlete operations:** effective-dated membership and sport participation.
3. **Training and competition operations:** verified participation, official results, and operational workflows.
4. **Registration and QR controls:** revocable credentials, check-in integrity, and offline reconciliation.
5. **Finance and welfare governance:** controlled records, approvals, and privacy-sensitive workflows.
6. **SAT evaluation:** versioned rules, lineage, explainability, and immutable assessment snapshots.
7. **Public projections:** privacy-reviewed publication contracts derived from canonical data.

No future feature should begin solely because it appears here. The relevant scope, source authority, risks, acceptance criteria, and independent-review needs must first be approved.

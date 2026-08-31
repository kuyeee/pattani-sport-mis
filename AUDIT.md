# Project Audit Matrix

This matrix is the central index for independent review. Each review must have a bounded issue, evidence, findings, and verification. Replace `Not reviewed` only when a named reviewer records evidence. Link confidential vulnerabilities privately rather than exposing them here.

Issue #24 and [ADR-0009](docs/decisions/0009-assessment-ready-management-scope.md) realign the former assessment-engine topics to criterion-informed management/evidence readiness. Topic changes below are scope corrections, not completed reviews or verified remediation; previous issues remain open with their history intact.

## Status legend

| Status | Meaning |
| --- | --- |
| Not reviewed | No reviewer has evaluated the item. |
| Under review | Scope and reviewer are identified; evidence gathering or analysis is active. |
| Passed | Evidence supports the required property with no open material finding. |
| Passed with findings | Review completed; non-blocking findings or accepted residual risks remain linked. |
| Failed | A material required property is not satisfied. |
| Blocked | Review cannot proceed because required evidence, authority, or implementation is unavailable. |

`Resolution status` should be `Open`, `Remediation in progress`, `Ready for re-review`, `Verified`, `Risk accepted`, or `Not applicable`. A code change alone does not justify `Verified`; provide re-review evidence or a regression test.

## Architecture

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Greenfield independence review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Bounded-context review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Operational data vs derived data review | Not reviewed | — | — | — | — | Not applicable |
| [ ] API and data-contract review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Coupling review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Scalability review | Not reviewed | — | — | — | — | Not applicable |

## Database and Data Architecture

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Canonical schema review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Primary key and foreign key review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Referential integrity review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Effective-dating review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Historical-data review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Released-package manifest and correction-history review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Migration safety review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Index review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Duplicate-data risk review | Not reviewed | — | — | — | — | Not applicable |

## Identity and Registry

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Person identity model review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Duplicate-person resolution review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Affiliation model review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Membership model review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Club data isolation review | Not reviewed | — | — | — | — | Not applicable |

## Security

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Authentication review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Authorization review | Not reviewed | — | — | — | — | Not applicable |
| [ ] RBAC review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Organization-scope isolation review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Field-level permission review | Not reviewed | — | — | — | — | Not applicable |
| [ ] PII exposure review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Secret exposure review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Import security review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Audit-log integrity review | Not reviewed | — | — | — | — | Not applicable |
| [ ] QR credential threat-model review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Session security review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Abuse-case review | Not reviewed | — | — | — | — | Not applicable |

## Privacy

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Data-minimization review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Sensitive-field review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Public projection review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Retention review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Data export review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Data deletion and historical preservation review | Not reviewed | — | — | — | — | Not applicable |

## Data Quality

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Identity duplication review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Validation-rule review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Import reconciliation review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Effective-date consistency review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Historical completeness review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Official-result integrity review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Data-lineage review | Not reviewed | — | — | — | — | Not applicable |

## Criteria and Evidence Readiness

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Criterion source/edition and local interpretation review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Population-definition review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Requirement applicability and evidence-mapping review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Exclusion-rule review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Historical-comparison review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Rounding-rule review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Coverage-not-compliance and missing-evidence visibility review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Double-count prevention review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Explainability review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Evidence-package authorization and source-version review | Not reviewed | — | — | — | — | Not applicable |

## QR and Registration

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Registration ownership review | Not reviewed | — | — | — | — | Not applicable |
| [ ] QR token security review | Not reviewed | — | — | — | — | Not applicable |
| [ ] QR replay review | Not reviewed | — | — | — | — | Not applicable |
| [ ] QR revocation review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Duplicate check-in review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Offline synchronization review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Scanner permission review | Not reviewed | — | — | — | — | Not applicable |
| [ ] PII exposure through QR review | Not reviewed | — | — | — | — | Not applicable |

## UX and Operations

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Staff workload review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Batch-action review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Exception-first workflow review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Accessibility review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Mobile workflow review | Not reviewed | — | — | — | — | Not applicable |
| [ ] Error-message usability review | Not reviewed | — | — | — | — | Not applicable |

## Testing

| Review item | Status | Reviewer | Review date | Issue or PR reference | Findings | Resolution status |
| --- | --- | --- | --- | --- | --- | --- |
| [ ] Unit-test coverage | Not reviewed | — | — | — | — | Not applicable |
| [ ] Integration tests | Not reviewed | — | — | — | — | Not applicable |
| [ ] Permission regression tests | Not reviewed | — | — | — | — | Not applicable |
| [ ] Data-quality regression tests | Not reviewed | — | — | — | — | Not applicable |
| [ ] Readiness/report and evidence-package regression tests | Not reviewed | — | — | — | — | Not applicable |
| [ ] Migration tests | Not reviewed | — | — | — | — | Not applicable |
| [ ] Staff-touch tests | Not reviewed | — | — | — | — | Not applicable |
| [ ] End-to-end tests | Not reviewed | — | — | — | — | Not applicable |

## Review record guidance

For each completed row, include the reviewer (person or team), ISO review date, public issue/PR reference where safe, a concise finding summary, and resolution status. Detailed evidence belongs in the scoped review issue or attached safe artifact. Confidential vulnerability references must be accessible only through the private reporting process.

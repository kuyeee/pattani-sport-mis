# Privacy Baseline

## Public repository boundary

This repository is public. It may contain source code, specifications, synthetic fixtures, and non-sensitive test output only. It must never contain real member, athlete, staff, club-contact, finance, welfare, identity, credential, import, database, backup, or production-log data.

Git history is difficult to erase reliably. If sensitive material appears, stop distribution, remove it from the proposed change, rotate any exposed credential, follow the security process, and coordinate history remediation without repeating the value publicly.

## Privacy principles

- **Purpose limitation:** collect and use a field only for an approved operational or legal purpose.
- **Data minimization:** prefer references, attestations, and coarse values over copied sensitive details.
- **Separation:** isolate credentials, identity evidence, welfare, finance, and public projections.
- **Least privilege:** enforce organization and field scope server-side.
- **Transparency:** document source, purpose, retention, recipients, and derivations.
- **History with restraint:** preserve integrity-relevant history without retaining unnecessary sensitive content forever.

## Data classes

| Class | Examples | Default handling |
| --- | --- | --- |
| Public projection | Approved organization labels, approved published results | Explicit allowlist and publication review |
| Internal operational | Registration state, affiliation, training participation | Authenticated, purpose- and scope-limited |
| Sensitive PII | Contacts, identity attributes, precise personal history | Field-level permissions, minimization, protected storage |
| Highly restricted | Authentication material, QR token material, welfare/finance details | Segregated access, strong audit, never public |
| Readiness and evidence reporting | Completeness findings, management aggregates, source references, package manifests | Purpose- and scope-limited; inherits sensitive source classification; no compliance verdict |

## M0.2 identity and session boundary

The [authentication and authorization proposal](authentication-authorization.md) retains Identity-owned accounts, credential references, sessions, and grants separately from Registry-owned people and Governance-owned appointments. Account identifiers, provider subjects, session metadata, authentication outcomes, and access-grant history are not public fields. Credentials, factor/recovery secrets, and raw sessions are Highly restricted; verifiers and minimized audit metadata still need access and retention controls.

Provider selection requires an explicit data-flow inventory covering claims received, recipients, residency, recovery channels, availability, account deletion/deprovisioning, and exit. No external identity provider or data transfer is authorized by M0.2. Session/device/network metadata must be minimized, purpose-bound, and retained only under a reviewed policy; no biometric template collection is proposed. Operational facts and released evidence packages remain separate from account lifecycle.

## Public projections

Public output must be built from an explicit schema of approved fields. Removing fields from an internal object at the final step is insufficient. Review small-group inference, historical linkage, free text, URLs, file metadata, and identifiers before publication.

## Retention and deletion

Retention periods require legal and governance approval and are not defined by this baseline. Design must support deletion or de-identification where required while preserving non-identifying evidence needed for official history, audit, or evidence integrity. A deletion must not silently rewrite a released package; retain only permitted minimized integrity evidence and a traceable correction/redaction notice.

## Data subject and export considerations

Future export and access workflows must authenticate the requester, scope fields, exclude other persons' data, record delivery, and protect the output. Bulk exports require explicit authorization, expiry, and monitoring. No export should become an undocumented alternate source of truth.

Criterion linkage does not automatically authorize collection or disclosure of every supporting document. Minimize the evidence package for its recipient and purpose; readiness gaps must not expose the existence of another club's restricted records.

## Review triggers

Independent privacy review is expected for new sensitive fields, new data sharing, public projections, bulk export/import, retention changes, identity matching, welfare/finance scope, automated eligibility, and any change that increases inference risk.

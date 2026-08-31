# Data Dictionary Baseline

This dictionary defines conceptual fields used in specifications. Physical names and types must be confirmed during schema design. Unless explicitly public, fields are internal.

## Common fields

| Field | Meaning | Constraints / classification |
| --- | --- | --- |
| `*_id` | Opaque stable identifier | Never derived from name, phone, national identifier, or organization label |
| `organization_id` | Owning or governing organization scope | Required for organization-scoped access decisions |
| `valid_from`, `valid_to` | Real-world effective interval | `valid_to` is exclusive; overlap rule is entity-specific |
| `recorded_at` | Time the system recorded the fact | Immutable |
| `recorded_by` | Actor or process reference | Required for attributable writes |
| `source_reference` | Safe reference to origin evidence | Must not contain secrets; access controlled |
| `status` | Versioned lifecycle state | Allowed transitions are explicit |
| `revision` | Monotonic entity revision | Used for concurrency and audit, not business meaning |

## Identity and registry

| Entity / field | Meaning | Key rules |
| --- | --- | --- |
| `Person.person_id` | Canonical person reference | Primary key; no semantic content |
| `Person.display_name` | Human-readable name | Sensitive; not unique; not a matching key alone |
| `PersonIdentityAttribute` | Restricted identity evidence | Minimized, encrypted or tokenized as appropriate, field-level access |
| `DuplicateCandidate` | Possible match requiring resolution | Stores reasons/scores safely; does not auto-merge |
| `IdentityResolution` | Attributable resolution decision | Preserves source records and reversal path |
| `Organization.organization_id` | Canonical organization reference | Stable across label changes |
| `Affiliation` | Person–organization relationship | Effective-dated; type and evidence required |
| `Membership` | Membership decision | Effective-dated; references person, does not copy identity data |

## M0.2 account and authorization concepts

These are conceptual fields, not a schema. Identity owns every field below unless the owner column says otherwise; references do not duplicate another context's facts. Retention and concrete types remain review gates.

| Entity / field group | Canonical owner | Meaning and controls |
| --- | --- | --- |
| `Account.account_id`, lifecycle state | Identity | Opaque stable principal; Internal; suspension invalidates access |
| `Account.person_id` | Identity owns link; Registry owns referenced Person | Optional attributable link; Sensitive; no name/contact copy |
| `Account.login_identifier`, provider issuer/subject reference | Identity owns binding; chosen provider owns its identity assertion | Sensitive; no identity matching by display name/email alone; provider not selected |
| Credential/authenticator reference, password verifier if first-party selected | Identity for local credentials; selected provider otherwise | Highly restricted; no plaintext secret, public projection, or logging |
| `Session` account reference, creation/activity/absolute expiry, assurance and revocation state | Identity | Sensitive metadata; raw session credential Highly restricted and never logged; policy checks current grants |
| Role definition and authorization policy version | Identity | Internal/security-sensitive; versioned rules, no privilege inferred from a name |
| `RoleGrant` account/role/organization references, allowed purpose, effective interval | Identity | Internal/security-sensitive; explicit deny-by-default scope; Registry still owns referenced Organization |
| `RoleGrant` granting/revoking actor, reason, approval reference, revision/history | Identity | Sensitive; attributable and history-preserving; no self-approval |
| Authorization audit actor/target/scope/action/outcome/time/correlation/approval metadata | Audit | Append-oriented minimized evidence; Identity supplies decision, not authority to alter its audit record |

Detailed requirements are in [authentication-authorization.md](authentication-authorization.md). Any implementation must add concrete constraints, nullability, access, retention, and recovery rules before migration review.

## Sports operations

| Entity / field | Meaning | Key rules |
| --- | --- | --- |
| `Sport.sport_id` | Controlled sport taxonomy value | Versioned taxonomy |
| `AthleteProfile` | Person participation in sport | Person and sport required; effective-dated where relevant |
| `TrainingActivity` | Stable activity and dated edition data | Edition date/time and organizer scope required |
| `TrainingParticipation` | Attendance/completion facts | Unique under declared activity/person role; completion requires participation |
| `Competition` | Stable competition concept | Does not hold mutable edition results |
| `EventEdition` | Dated competition occurrence | Historical editions preserved |
| `Entry` | Athlete/team event entry | Eligibility decision and source recorded |
| `OfficialResult` | Verified result revision | Verification authority, state, revision, and evidence required |

## Registration and QR

| Entity / field | Meaning | Key rules |
| --- | --- | --- |
| `Registration.registration_id` | Event registration reference | Owner, event edition, lifecycle, and organization scope required |
| `QRCredential.credential_id` | Server-side credential reference | Random, expiring, revocable; QR contains no PII |
| `QRCredential.token_digest` | One-way verifier for presented token | Never log or return the raw token |
| `CheckInEvent` | Scan observation and decision | Append-oriented, idempotency/replay signal, scanner authority |

## Governance, funding, and welfare

| Entity / field | Meaning | Key rules |
| --- | --- | --- |
| `GovernanceRecord` | Appointment, approval, or decision | Authority and effective interval required |
| `FundingRecord` | Restricted funding fact | Approval and audit references; separate financial controls pending |
| `WelfareRecord` | Highly sensitive welfare fact | Strict field permissions and retention policy required |

## Assessment readiness and source traceability

These fields are conceptual management/evidence contracts, not a physical schema or scoring design. Source documents retain their original owner's classification. See [assessment-readiness.md](assessment-readiness.md).

| Entity / field group | Canonical owner | Meaning and key rules |
| --- | --- | --- |
| `CriterionReference` identifier, authority, source/document reference, edition, clause, effective period | SAT Interaction | Traceable source reference; Internal unless publication approved; no invented score/weight |
| `ReadinessRequirement` identifier, version, criterion reference, workflow, evidence type, responsible context, period and applicability reason | Governance | Attributable local interpretation; versioned; does not rewrite the external criterion or imply compliance |
| `EvidenceLink` requirement/source identifiers and versions, organization, purpose, actor, time, supersession | Governance owns link; operational context owns referenced content | Sensitive when revealing restricted facts; permission checked at reference and export; no duplicate canonical document |
| `ReadinessObservation` requirement version, source population/period/revisions, status, missing items, exclusions, run time and rule version | Data Quality | Derived evidence state, not assessment score or pass/fail; unauthorized source existence must not leak |
| Report definition/version, populations, aggregates, exclusions, rounding if applicable and source references | Analytics | Management read model; reproducible; coverage is not a compliance percentage |
| `EvidencePackage` identifier, recipient, purpose, period, criterion/source/report versions, manifest, content identity and release/supersession metadata | SAT Interaction | Classification inherits sensitive contents; stable released manifest; no assessment-close semantics |
| Source/lineage edge for a report or observation | Analytics or Data Quality, respectively | Owned derived metadata linking to operational source versions; cannot alter the source |

## Classification legend

- **Public:** intentionally approved projection field.
- **Internal:** normal operational field restricted to authorized roles/scopes.
- **Sensitive:** PII, confidential governance, or security-relevant field requiring field-level controls.
- **Highly restricted:** credentials, welfare, detailed finance, identity evidence, or similarly high-impact data.

Every physical schema proposal must extend this dictionary with type, nullability, uniqueness, foreign keys, indexing, retention, owner, classification, and public-projection status.

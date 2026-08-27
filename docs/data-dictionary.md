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

## Evaluation and lineage

| Entity / field | Meaning | Key rules |
| --- | --- | --- |
| `IndicatorDefinition.version` | Immutable rule version | Source, population, exclusions, aggregation, rounding, bands required |
| `IndicatorObservation.value` | Derived indicator result | Never manually asserted as an operational fact |
| `LineageEdge` | Link from output to source or intermediate input | Includes transformation/rule version |
| `AssessmentSnapshot.snapshot_id` | Immutable assessment-close identity | Content/rule identity, close authority, and revision link required |
| `AssessmentSnapshot.input_digest` | Integrity digest of closed inputs | Digest algorithm and canonicalization version recorded |

## Classification legend

- **Public:** intentionally approved projection field.
- **Internal:** normal operational field restricted to authorized roles/scopes.
- **Sensitive:** PII, confidential governance, or security-relevant field requiring field-level controls.
- **Highly restricted:** credentials, welfare, detailed finance, identity evidence, or similarly high-impact data.

Every physical schema proposal must extend this dictionary with type, nullability, uniqueness, foreign keys, indexing, retention, owner, classification, and public-projection status.

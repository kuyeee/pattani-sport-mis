# Canonical Core Specification

- **Status:** Proposed
- **Scope:** Minimum shared identities and vocabularies; no SQL schema or migration

The canonical core supplies stable references used across bounded contexts. It does not become a shared dumping ground. Each fact has one owner, and modules store the canonical identifier rather than copying mutable labels or sensitive attributes.

## Common rules

- Identifiers are opaque, stable, non-recycled, and contain no name, national identifier, phone, organization code, or mutable business meaning.
- Internal identifiers are not automatically public. Public identifiers are separate, revocable/replaceable when appropriate, and expose no sequence or PII.
- Record timestamps (`recorded_at`) are distinct from real-world effective dates.
- Corrections create attributable revisions and preserve operational and released-evidence history.
- Fields are minimized; extensions require owner, purpose, classification, retention, validation, and projection decisions.

## Person

| Property | Specification |
| --- | --- |
| Identity | Opaque `person_id` assigned by Registry; never a government identifier or account identifier. |
| Grain | One canonical record per resolved human identity, with unresolved source records/candidates preserved until an attributable decision. |
| Required fields | `person_id`, lifecycle/status, minimal display/identification attributes justified for resolution, `recorded_at`, `recorded_by`, revision. Exact name/evidence fields remain an open privacy decision. |
| Effective dating | Person existence is not modeled as a membership period. Names and identity attributes that change over time may use effective-dated/revisioned values; validity is separate from recording time. |
| Source ownership | Registry owns canonical Person and identity resolution. Identity owns accounts; domain contexts own relationships to Person. |
| Audit requirements | Create, sensitive-field view/change, duplicate candidate, merge/unmerge/correction, status change, export, and public-projection decision are attributable. No silent merge or destructive consolidation. |
| Public identifiers | Optional `public_person_id` only if an approved publication purpose exists; not derivable from `person_id`, membership number, or PII. Default is no public person identifier. |
| PII classification | Record is Sensitive; identity evidence and government/contact attributes are Highly restricted. `person_id` remains Internal even though opaque. |

## Organization

| Property | Specification |
| --- | --- |
| Identity | Opaque `organization_id` assigned by Registry; stable across name/status changes. |
| Grain | One legal/recognized organizational entity or approved organizational unit per record. Club-specific operations extend the record in Club rather than duplicating it. |
| Required fields | `organization_id`, organization type, canonical name/label, lifecycle/status, governing-parent reference when approved, `recorded_at`, `recorded_by`, revision. Legal/registration fields require separate privacy/governance approval. |
| Effective dating | Names, recognition, hierarchy, and statuses that change over time are effective-dated; prohibited hierarchy overlap/cycle rules must be defined. |
| Source ownership | Registry owns Organization identity and canonical attributes. Club owns club operational profile; Governance owns appointments/decisions. |
| Audit requirements | Create, identity correction, type/status/hierarchy change, merge/supersession, and public projection are attributable with effective date and authority. |
| Public identifiers | A separate stable public organization slug/code may be issued through an approved projection; it cannot become the internal PK and must handle rename/collision history. |
| PII classification | Organization identity is generally Internal and may have Public fields; contacts and sole-person/small-group details are Sensitive. |

## Sport

| Property | Specification |
| --- | --- |
| Identity | Opaque `sport_id` assigned by Registry, independent of display name or external taxonomy code. |
| Grain | One approved sport concept at the declared taxonomy level. Discipline/category/classification concepts must not be collapsed into Sport without a taxonomy decision. |
| Required fields | `sport_id`, canonical label, taxonomy type/version, lifecycle/status, effective interval when changed, `recorded_at`, `recorded_by`, revision. |
| Effective dating | Renames, activation/retirement, and mapping to external taxonomy are effective-dated/versioned; historical records retain the referenced meaning. |
| Source ownership | Registry owns the controlled Sport vocabulary. Sports modules own participation, training, competition, and classification facts that reference it. |
| Audit requirements | Create, rename, merge/split, retirement, external mapping, and effective-date change require authority, rationale, and impact analysis for historical/derived data. |
| Public identifiers | Optional approved stable public sport code/slug separate from `sport_id`; external codes record source and version. |
| PII classification | Non-PII. Internal lifecycle and mapping evidence may be restricted; approved labels/codes may be Public. |

## Role

| Property | Specification |
| --- | --- |
| Identity | Opaque `role_id` assigned by Identity policy ownership; a stable machine key may exist but is versioned and not authorization by itself. |
| Grain | One defined authorization responsibility set, not one person assignment, job title string, or organization affiliation. |
| Required fields | `role_id`, stable role key, display label, purpose, allowed policy references, scope type, lifecycle/status, policy version, `recorded_at`, `recorded_by`, revision. |
| Effective dating | Role definitions and grants are separately effective-dated/versioned. A changed permission set creates a new policy version and triggers session/grant review. |
| Source ownership | Identity owns role definitions and grants. Registry owns Person/Organization; Governance may authorize appointments but cannot directly grant application permission. |
| Audit requirements | Definition/policy change, grant, revoke, scope change, emergency access, and use of high-risk privilege are attributable; stale sessions are revoked as required. |
| Public identifiers | None by default. Public role labels in approved governance projections are display data and not authorization identifiers. |
| PII classification | Role definition is Internal; assignments/grants are Sensitive security metadata. Credential/session material is Highly restricted. |

## Fiscal Period

| Property | Specification |
| --- | --- |
| Identity | Opaque `fiscal_period_id` assigned by Registry; human label and year are attributes, not the PK. |
| Grain | One formally governed reporting/accounting period under a declared calendar and authority. It must not be conflated with event edition or evidence-package revision. |
| Required fields | `fiscal_period_id`, label, calendar/system, start date, exclusive end date, lifecycle/status, governing authority/source, `recorded_at`, `recorded_by`, revision. |
| Effective dating | The period interval is intrinsic. Corrections are revisioned and cannot silently reinterpret closed finance or released-evidence history. Overlaps/gaps must follow an explicit policy. |
| Source ownership | Registry owns canonical period identity; Governance approves authority where required. Finance, Analytics, and SAT Interaction reference it. |
| Audit requirements | Create, date/label correction, open/close/reopen state, supersession, and downstream impact are recorded. Changes after use require independent review. |
| Public identifiers | An approved public label/code may be exposed; internal ID and workflow state remain internal unless explicitly projected. |
| PII classification | Non-PII. Internal approval, close, and revision metadata may be restricted. |

## Open schema questions

- Minimum identity attributes needed to distinguish persons lawfully and safely.
- Organization taxonomy, hierarchy, recognition authority, and club extension rules.
- Sport versus discipline/category/classification taxonomy and source authority.
- Role policy representation and separation of appointment, affiliation, and permission.
- Fiscal/calendar authority and relationship between fiscal, operational, competition, and evidence-reporting periods.
- Public-identifier need, lifecycle, enumeration risk, and projection approval for each entity.

These questions must be resolved through scoped issues and accepted ADR/schema reviews before migrations are written.

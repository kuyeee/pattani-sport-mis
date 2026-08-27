# Domain Model Baseline

This conceptual model establishes names, ownership, and invariants. It is not a database schema and does not authorize feature implementation.

## Identity and organizations

### Person

A unique human represented by an opaque `person_id`. Names, contacts, government identifiers, and other sensitive attributes are not identity keys. Potential duplicates are reviewed through an attributable resolution process; records are never silently merged.

### Organization

An association, club, or other approved organizational unit represented by `organization_id`. Organization hierarchy does not automatically grant data access.

### Affiliation

An effective-dated relationship between a person and an organization, with role/type, valid interval, evidence status, and lifecycle state. Affiliation is not authentication and does not itself grant a permission.

### Membership

An effective-dated association membership decision owned by the membership context. It references a person and relevant organization; it does not copy the person profile.

## Sports operations

### AthleteProfile

The sports-specific relationship between a person and one or more sports, disciplines, or classifications. A person may exist without being an athlete; an athlete record must reference an approved sport taxonomy.

### TrainingActivity and Participation

`TrainingActivity` describes an approved activity edition. `TrainingParticipation` connects a person to the activity with attendance and completion facts. Completion cannot exist without a valid participation record.

### Competition, EventEdition, Entry, and OfficialResult

`Competition` is the stable concept; `EventEdition` represents a dated occurrence. `Entry` records eligible participation. `OfficialResult` is a verified, attributable revision for an entry or event and cannot exist for an unverified competition edition.

## Registration and credentials

### Registration

An owned request or approval to participate in a specific event edition. It references canonical persons and events.

### QRCredential

A revocable, expiring credential reference for a registration. The QR payload must not expose PII or serve as the canonical registration record.

### CheckInEvent

An append-oriented observation from an authorized scanner, including credential reference, device/operator context, time, disposition, and reconciliation state. Duplicate/replayed observations remain auditable.

## Governance, finance, and welfare

### GovernanceRecord

An attributable appointment, decision, approval, or evidence record with explicit authority and effective period.

### FundingRecord

A restricted record describing authorized funding decisions and accounting references. Detailed financial design requires separate review.

### WelfareRecord

A highly restricted case or benefit record. Public projections must not reveal case existence unless an explicit lawful policy permits it.

## Evaluation

### IndicatorDefinition

A versioned definition containing source authority, population, eligibility, exclusions, aggregation, rounding, score bands, and effective period.

### IndicatorObservation

A derived result linked to a definition version, assessment period, input lineage, validation status, and calculation evidence.

### AssessmentSnapshot

An immutable close package containing input references or content hashes, semantic/rule versions, exclusions, results, rounding, approver, close time, and revision relationship.

## Audit

### AuditEvent

An append-oriented record of a security- or integrity-relevant action containing actor, action, target reference, organization scope, time, outcome, correlation identifier, and safe metadata. Audit logs do not store secrets or unnecessary PII.

## Cross-cutting invariants

- Identifiers are opaque and stable; display values are mutable attributes.
- Every organization-scoped record carries or can deterministically derive its scope.
- Temporal validity and system timestamps are distinct.
- Derived data never replaces operational facts.
- A public projection is an explicit contract, not a filtered internal object by convention.
- Destructive merge, correction, and snapshot revision actions require traceable authority.

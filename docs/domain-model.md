# Domain Model Baseline

This conceptual model establishes names, ownership, and invariants. It is not a database schema and does not authorize feature implementation.

## Identity and organizations

### Account, RoleGrant, and authentication boundary

Identity owns application accounts, credential/provider references, sessions, role definitions/grants, and authorization policy versions. An `Account` is not a `Person`; any link is an attributable reference to Registry, never a copied person profile. A `RoleGrant` records account, role, scope, purpose, effective interval, grant/revocation authority, and safe approval evidence. Governance appointments and operational affiliations do not automatically grant application privileges.

[The M0.2 authentication and authorization contract](authentication-authorization.md) defines the proposed session, MFA, recovery, and contextual policy boundary. Credential-provider selection remains open pending hosting/identity evidence. No physical schema or authentication implementation is authorized here.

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

## Assessment readiness and evidence

These concepts support management and evidence preparation, not assessment scores, verdicts or certification. [The readiness contract](assessment-readiness.md) defines their boundaries.

### CriterionReference

SAT Interaction owns a reference to the authoritative source, edition, clause and effective period. It does not invent scoring rules or store a second copy of operational facts.

### ReadinessRequirement and EvidenceLink

Governance owns a versioned local mapping from a criterion reference to an operational workflow, evidence type, responsible context and period. An EvidenceLink points from that requirement to the owning record/document revision with scope, purpose and attribution. Source content remains with its existing owner.

### ReadinessObservation

Data Quality owns derived completeness findings for a requirement version, inspected population/period and source revisions. Statuses such as missing, linked, needs attention and not applicable express evidence state, not a criterion pass/fail or assessment outcome.

### EvidencePackage

SAT Interaction owns a recipient/purpose-scoped manifest of criterion, report and evidence references, source versions, content identities, release authority and supersession history. A released package records what was shared; later corrections do not silently replace it. It is not an assessment-close snapshot.

## Audit

### AuditEvent

An append-oriented record of a security- or integrity-relevant action containing actor, action, target reference, organization scope, time, outcome, correlation identifier, and safe metadata. Audit logs do not store secrets or unnecessary PII.

## Cross-cutting invariants

- Identifiers are opaque and stable; display values are mutable attributes.
- Every organization-scoped record carries or can deterministically derive its scope.
- Temporal validity and system timestamps are distinct.
- Derived data never replaces operational facts.
- A public projection is an explicit contract, not a filtered internal object by convention.
- Destructive merge, source correction, and released-package supersession actions require traceable authority.

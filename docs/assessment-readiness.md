# Assessment-ready Association Management

- **Status:** User-confirmed product direction; specification proposed for implementation planning
- **Scope decision:** [ADR-0009](decisions/0009-assessment-ready-management-scope.md), Issue #24
- **Purpose:** Manage the association's work so records and evidence are ready when an assessment is requested

Pattani Sport MIS is an **assessment-ready management system**, not an assessment engine. Criteria inform the design of everyday workflows, required records, evidence organization, and management reports. The system does not calculate assessment scores, rank association quality, issue pass/fail verdicts, or certify compliance.

## In scope for design, not implementation in M0

Start with a design traceability checklist linking criteria to useful ordinary workflows and their records. This does not require a generic runtime criterion builder, a new assessment application, or all concepts below to become database tables. Implement only separately authorized workflow improvements that reduce staff work; documentary mappings may be sufficient initially.

- Keep a reference to the authoritative criterion document, edition, clause, and applicable period without inventing its meaning.
- Map a criterion to the operational work and evidence that can support it, with an owner and a versioned local interpretation.
- Capture evidence through ordinary workflows; reuse stable references rather than asking staff to re-enter the same facts for assessment.
- Show missing, stale, conflicting, inaccessible, or unlinked evidence as work to address.
- Produce permission-scoped management reports and an evidence index/package for a stated purpose, period, and recipient.
- Preserve source revisions, export manifests, corrections, and correspondence so staff can explain what was supplied and when.

Criterion linkage is neither an instruction to collect every possible personal field nor proof that the association satisfies the criterion. A new collection requirement needs operational purpose, minimization, ownership, retention, and authorization decisions.

## Outside the product scope

- An internal SAT scoring/calculation module, assessment weights or score bands.
- Automated or manually entered association-assessment scores as MIS-owned truth.
- An official assessment-close/reopen workflow or a certification/pass/fail decision.
- A dedicated assessor portal or evaluator role merely because criteria inform design.
- Changing operational facts to obtain a better assessment outcome.

Competition scores/results, welfare eligibility decisions, technical test outcomes, and data-validation pass/fail are distinct operational/technical concepts; this boundary does not remove them or authorize their implementation. Correspondence from an external body may be retained as a source document by SAT Interaction when separately authorized; it is not recalculated or recertified by the MIS.

## Ownership without a new scoring module

| Concept | Canonical owner | Contract |
| --- | --- | --- |
| CriterionReference | SAT Interaction | Authority/source reference, edition, clause identifier, effective period and document identity; reference only, no invented weights or threshold |
| ReadinessRequirement | Governance | Versioned local mapping from criterion reference to operational workflow, evidence type, responsible context and period; interpretation/applicability decision with reason |
| Operational record/document | Its existing operational context | Original fact, document revision, verification/correction and access policy; no copy becomes a new master |
| EvidenceLink | Governance | Versioned link from a readiness requirement to an owned record/document revision, with purpose, scope, actor and time; the source remains with its owner |
| ReadinessObservation | Data Quality | Derived evidence-completeness findings using a requirement version, source population/period and inspected source revisions; not an assessment verdict |
| Management report | Analytics | Scoped operational aggregates and readiness summaries with source/definition versions, exclusions and refresh time |
| EvidencePackage | SAT Interaction | Recipient/purpose/period, criterion and source revision references, minimized export manifest, content identity, preparation/release actor and supersession history |
| Follow-up task | Work Queue | Missing-evidence assignment/deadline referencing the owning requirement/finding; cannot change facts or declare compliance |

These are conceptual contracts, not physical tables, endpoints, migrations, or implemented features. No new SAT Evaluation bounded context is retained.

## Workflow and evidence states

The intended workflow is: reference a criterion, map it to existing work, capture records during that work, link evidence, identify gaps, resolve them through the owner, and prepare a scoped package when needed.

Readiness observations may use `missing`, `linked`, `needs_attention`, or `not_applicable`:

- `linked` means the required link was found, not that the evidence is sufficient or the criterion is passed;
- `needs_attention` includes stale versions, period mismatches, invalid source state, missing interpretation, or conflicting facts;
- `not_applicable` requires an attributable applicability decision and reason; it cannot silently disappear from a report's denominator; and
- inaccessible evidence must not leak its contents or existence to an unauthorized actor. A permitted completeness report cannot imply full coverage when part of the authorized population could not be checked.

The source fact/document retains its separate operational validation status. Dashboards must label counts as records/evidence coverage, never as an assessment score or official readiness certification. Source population, period, missing items, exclusions, definition version and refresh time accompany aggregates. No universal percentage or threshold is invented by this specification.

## Example (illustrative, not an authoritative criterion)

If a referenced criterion asks for meeting evidence, Governance already owns the meeting, agenda, minutes, resolutions, and follow-up decisions. A readiness requirement links to those records and identifies missing minutes or unresolved documentation tasks. Staff correct the source workflow once; reports reuse the references. The MIS does not assign a meeting score or conclude that the criterion is passed.

## Evidence package and correction controls

- Draft packages can change under normal authorization. A released package records a stable manifest of the versions actually shared, with safe content identities and release history.
- Later source corrections do not rewrite a released package silently. Create a superseding package or a traceable correction/redaction notice as appropriate.
- Package release is an operational disclosure action, not assessment close, approval of association quality, or permission to export all underlying data.
- Recheck object/field/purpose/recipient authorization at export. Apply minimization and disclose material quality gaps; unresolved Critical integrity or privacy findings block release of the affected package as a reliable evidence set.
- Preserve controlled partial working reports where authorized, prominently marked incomplete; never fabricate or suppress missing evidence to show success.
- Actual files, manifests containing PII, and external criterion documents subject to restrictions stay outside the public repository.

## Required future verification

Tests must cover criterion/source version binding, one fact referenced without duplicate entry, missing and stale evidence, effective-period boundaries, multiple clubs, field/purpose-limited exports, explicit exclusions/applicability, repeatable counts, source correction and package supersession. Assert that `linked` does not become a pass verdict and that an exported package has no scoring/certification side effect.

Exact criteria, local interpretations, retention periods, report layouts and package implementation need separate requirements. No actual SAT criteria, thresholds, authority, official results or feature code are introduced here.

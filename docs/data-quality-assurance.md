# Data Quality Assurance Framework

## Purpose

Data quality is a controlled, evidence-producing process, not a final cleanup step. Rules apply from ingestion through canonical records, management reports, evidence-readiness checks, and controlled evidence-package release. They do not score the association or decide whether a criterion is passed. See [assessment-readiness.md](assessment-readiness.md).

## Quality dimensions

| Dimension | Question | Example evidence |
| --- | --- | --- |
| Accuracy | Does the record correctly represent the supported real-world fact? | Verification source, correction history, sampled reconciliation |
| Completeness | Are required records and fields present for the declared population and period? | Coverage counts, missing-evidence report, affected-output gate |
| Consistency | Do related records and definitions agree across time and contexts? | Constraint results, temporal and cross-record checks |
| Validity | Does the value obey type, range, taxonomy, lifecycle, and business rules? | Validation outcome and rule version |
| Uniqueness | Is one real-world fact represented once at its canonical level? | Unique constraints, duplicate-candidate workflow |
| Timeliness | Was the fact recorded and verified within the period required for its use? | Event, received, verified, and package-release timestamps |
| Traceability | Can a value be followed to source, transformations, decisions, and actor? | Lineage graph, source reference, audit correlation |
| Verifiability | Can an independent reviewer reproduce or substantiate the value? | Immutable input/rule versions, deterministic tests, evidence access |

## Data lifecycle concepts

### Raw Fact

An attributable observation or submission retained with source, event time, received time, organization scope, and safe evidence reference. Raw does not mean trusted.

### Validation

A versioned rule evaluation that produces `pass`, `fail`, `warning`, or `needs review` plus severity and evidence. Validation must not silently rewrite the submitted fact.

### Canonical Data

The accepted, authoritative representation owned by one domain context. Promotion requires permission, validation, identity resolution where relevant, and reconciliation. Corrections preserve history.

### Semantic Layer

Versioned definitions of populations, categories, operational eligibility, exclusions, temporal meaning, and relationships used consistently by management reports and evidence checks. Local mappings reference an authoritative criterion edition without inventing its scoring meaning.

### Readiness Observation and Management Aggregate

A derived observation identifies missing, linked or problematic evidence against a versioned readiness requirement. A management aggregate counts or summarizes authorized operational facts. Both record source population, period, exclusions, rule/definition version, source revisions and run time; aggregates also record aggregation/rounding where relevant. Neither is an assessment score or compliance verdict.

### Lineage

The traversable relationship from a derived value through transformations and semantic definitions to canonical/raw inputs and authoritative evidence. Lineage records rule versions and exception decisions.

### Released Evidence Package

SAT Interaction owns a stable manifest of the criterion/source/report versions, recipient, purpose, period, known gaps, and evidence actually released. Later corrections create a superseding package or an attributable correction/redaction notice. Release records disclosure, not assessment close or certification.

## Rule specification

Every data-quality rule should declare:

- stable rule identifier and version;
- owner and affected entity/fields;
- dimension and rationale;
- population and evaluation time;
- deterministic condition and tolerance;
- severity and whether it blocks promotion, publication, or release of the affected evidence package;
- safe remediation/exception workflow;
- evidence and lineage produced; and
- regression examples using synthetic data.

## Severity and gates

| Severity | Meaning | Default action |
| --- | --- | --- |
| Critical | Could invalidate identity, authorization, official results, financial/welfare integrity, or the authenticity/privacy of released evidence. | Quarantine affected data and block affected promotion/publication/evidence release until resolved or governed reclassification is independently verified. |
| High | Material quality failure likely to affect operations, reporting, or evidence reliability. | Block affected promotion/output; remediation required before reliance. |
| Medium | Meaningful issue with bounded impact or a controlled workaround. | Enter exception queue, disclose in relevant output, remediate to an agreed deadline. |
| Low | Minor defect unlikely to change a decision. | Track and correct through normal maintenance. |

Severity cannot be lowered merely to make a report or package appear complete. Reclassification requires evidence, authority, reason, and audit history. Missing an ordinary evidence item is not automatically Critical; classify its actual operational/privacy/integrity impact and show the gap honestly.

## Baseline example rules

| Example rule | Dimensions | Default severity | Expected control |
| --- | --- | --- | --- |
| Possible duplicate person | Uniqueness, accuracy | High; Critical when it changes protected eligibility or official facts | Hold conflicting promotion/report use; human identity resolution with reversible evidence. |
| Athlete without sport | Completeness, validity | High | Reject athlete activation until an approved taxonomy reference exists. |
| Invalid affiliation period | Consistency, validity | High | Reject invalid interval or prohibited overlap; preserve submitted evidence for reconciliation. |
| Training completion without participation | Consistency, accuracy | High | Reject completion; require attributable participation or correction. |
| Official result without verified competition | Validity, verifiability | Critical | Prevent result from becoming official or being exported as verified evidence; require authorized verification. |
| Historical edition missing | Completeness, traceability | Medium; High if required for comparison | Flag historical gap, exclude transparently, and block affected comparison when material. |
| One source counted twice in a management report | Uniqueness, consistency | High | Reconcile unique source references and grouping/period definitions; do not inflate evidence coverage. |
| Required minutes have no linked document | Completeness, verifiability | Medium; High if needed for the intended package | Show missing evidence and assign source-owner follow-up; do not fabricate a record or declare a failed criterion. |
| Evidence linked to an obsolete criterion/source revision | Consistency, traceability | High | Flag needs attention, preserve old link, and resolve mapping/version before relying on the output. |

## Processing and exception workflow

1. Evaluate structural and security checks before parsing/promoting input.
2. Evaluate record, relationship, temporal, duplication, and population rules.
3. Quarantine failures from canonical promotion; do not drop valid rows silently.
4. Route exceptions by severity, owner, organization scope, and deadline.
5. Record correction, waiver, merge, or exclusion decisions with authority and reason.
6. Re-run affected rules and downstream derivations.
7. Verify lineage and disclose accepted residual exceptions.

Bulk imports require idempotency, row-level outcomes, totals reconciliation, partial-failure policy, and evidence that a retry cannot duplicate accepted facts.

## Report and evidence-release controls

Before presenting a report as reliable or releasing its evidence package, demonstrate:

- no unresolved Critical privacy/integrity finding in the affected output;
- an explicit source population, period, inspected scope and missing evidence;
- no prohibited double counting;
- traceable criterion, readiness-requirement, source and report versions;
- reproducible management counts and any declared rounding;
- visible exclusions, applicability reasons and unresolved exceptions;
- recipient/purpose/field authorization and a stable released manifest; and
- regression evidence for source linkage, gap visibility and package integrity.

An incomplete working report may be retained for authorized staff with prominent limitations. Missing evidence must never be hidden to display success, and a linked or complete evidence set never automatically becomes a passed criterion. Critical failures block release of the affected package as reliable evidence; no assessment-close engine or verdict is created by this gate.

## Measurement and reporting

Quality dashboards should report counts and rates by rule, severity, context, organization scope, event period, age, and resolution state without exposing PII. Track recurrence, time to detection, time to resolution, reopened findings, import reconciliation differences, and lineage gaps. Aggregate metrics must not hide small high-severity populations.

## Verification strategy

Use database constraints for invariants, deterministic validation tests, property and boundary tests, import reconciliation cases, permission-aware quality checks, historical fixtures, source-link traversal, repeated report counts and package-manifest integrity tests. Production-like tests use synthetic data only in the public repository. Tests must distinguish data-validation pass/fail from criterion compliance, which the MIS does not decide.

# Data Quality Assurance Framework

## Purpose

Data quality is a controlled, evidence-producing process, not a final cleanup step. Rules apply from ingestion through canonical records, semantic interpretation, derived indicators, and assessment close.

## Quality dimensions

| Dimension | Question | Example evidence |
| --- | --- | --- |
| Accuracy | Does the record correctly represent the supported real-world fact? | Verification source, correction history, sampled reconciliation |
| Completeness | Are required records and fields present for the declared population and period? | Coverage metrics, missingness report, close gate |
| Consistency | Do related records and definitions agree across time and contexts? | Constraint results, temporal and cross-record checks |
| Validity | Does the value obey type, range, taxonomy, lifecycle, and business rules? | Validation outcome and rule version |
| Uniqueness | Is one real-world fact represented once at its canonical level? | Unique constraints, duplicate-candidate workflow |
| Timeliness | Was the fact recorded and verified within the period required for its use? | Event, received, verified, and close timestamps |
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

Versioned definitions of populations, categories, eligibility, exclusions, temporal meaning, and relationships used consistently by reports and evaluation.

### Derived Indicator

A deterministic output calculated from semantic inputs. It records definition/rule version, population, exclusions, aggregation, rounding, execution time, and lineage. It is never entered as a substitute for missing operational facts.

### Lineage

The traversable relationship from a derived value through transformations and semantic definitions to canonical/raw inputs and authoritative evidence. Lineage records rule versions and exception decisions.

### Snapshot

An immutable assessment-close package containing the accepted inputs or their verifiable identity, rule versions, validation results, exclusions, outputs, approvals, and close time. Later corrections create a new revision; they do not mutate history.

## Rule specification

Every data-quality rule should declare:

- stable rule identifier and version;
- owner and affected entity/fields;
- dimension and rationale;
- population and evaluation time;
- deterministic condition and tolerance;
- severity and whether it blocks promotion, publication, or assessment close;
- safe remediation/exception workflow;
- evidence and lineage produced; and
- regression examples using synthetic data.

## Severity and gates

| Severity | Meaning | Default action |
| --- | --- | --- |
| Critical | Could invalidate identity, authorization, official results, financial/welfare integrity, or an assessment conclusion. | Quarantine affected data and **block assessment close** until resolved or governed reclassification is independently verified. |
| High | Material quality failure likely to affect operations, reporting, or indicator results. | Block affected promotion/output; remediation required before reliance. |
| Medium | Meaningful issue with bounded impact or a controlled workaround. | Enter exception queue, disclose in relevant output, remediate to an agreed deadline. |
| Low | Minor defect unlikely to change a decision. | Track and correct through normal maintenance. |

Severity cannot be lowered merely to pass a close gate. Reclassification requires evidence, authority, reason, and audit history.

## Baseline example rules

| Example rule | Dimensions | Default severity | Expected control |
| --- | --- | --- | --- |
| Possible duplicate person | Uniqueness, accuracy | High; Critical when it changes eligibility/double counting at close | Hold conflicting promotion/assessment use; human identity resolution with reversible evidence. |
| Athlete without sport | Completeness, validity | High | Reject athlete activation until an approved taxonomy reference exists. |
| Invalid affiliation period | Consistency, validity | High | Reject invalid interval or prohibited overlap; preserve submitted evidence for reconciliation. |
| Training completion without participation | Consistency, accuracy | High | Reject completion; require attributable participation or correction. |
| Official result without verified competition | Validity, verifiability | Critical | Prevent result from becoming official or entering assessment; require authorized verification. |
| Historical edition missing | Completeness, traceability | Medium; High if required for comparison | Flag historical gap, exclude transparently, and block affected comparison when material. |
| Event counted in conflicting SAT categories | Uniqueness, consistency | Critical | Block assessment close; resolve category/rule mapping and rerun lineage checks. |
| SAT indicator calculated from incomplete data | Completeness, verifiability | Critical | Block publication and assessment close; identify missing population/input and recalculate. |

## Processing and exception workflow

1. Evaluate structural and security checks before parsing/promoting input.
2. Evaluate record, relationship, temporal, duplication, and population rules.
3. Quarantine failures from canonical promotion; do not drop valid rows silently.
4. Route exceptions by severity, owner, organization scope, and deadline.
5. Record correction, waiver, merge, or exclusion decisions with authority and reason.
6. Re-run affected rules and downstream derivations.
7. Verify lineage and disclose accepted residual exceptions.

Bulk imports require idempotency, row-level outcomes, totals reconciliation, partial-failure policy, and evidence that a retry cannot duplicate accepted facts.

## Assessment close controls

Before close, the system must demonstrate:

- no unresolved Critical data-quality finding in the assessment scope;
- defined and measured population completeness;
- no prohibited double counting;
- approved source and semantic/rule versions;
- reproducible values before and after rounding;
- traceable exclusions and exceptions;
- immutable input/rule identity and authorized approval; and
- regression results for indicator and snapshot integrity.

If a Critical rule fails, assessment close is blocked. Emergency override is not a normal workflow; any legally necessary exceptional action requires documented governing authority, explicit invalid/incomplete status, preserved evidence, and independent post-action review.

## Measurement and reporting

Quality dashboards should report counts and rates by rule, severity, context, organization scope, event period, age, and resolution state without exposing PII. Track recurrence, time to detection, time to resolution, reopened findings, import reconciliation differences, and lineage gaps. Aggregate metrics must not hide small high-severity populations.

## Verification strategy

Use database constraints for invariants, deterministic validation tests, property and boundary tests, import reconciliation cases, permission-aware quality checks, historical fixtures, lineage traversal tests, and snapshot recomputation. Production-like tests use synthetic data only in the public repository.

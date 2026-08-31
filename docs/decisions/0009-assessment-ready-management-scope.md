# ADR-0009: Assessment-ready management, not an assessment engine

- **Status:** Proposed
- **Decision date:** 2026-08-31
- **Decision authority:** User-confirmed product scope in the current task; Issue #24
- **Decision:** Use assessment criteria as design inputs for operational records, evidence readiness and reporting; exclude scoring and assessment verdicts

## Context

Earlier proposed documents described SAT Evaluation, derived assessment scores and assessment-close snapshots. The user clarified that this is an internal association management system: criteria are mentioned to make the operating environment and evidence suitable for an assessment, not to make the MIS perform that assessment.

The product direction is explicit. This ADR remains Proposed as a repository change pending maintainer disposition; that status does not authorize continuing to design the excluded scoring engine.

## Decision

Adopt [assessment-readiness.md](../assessment-readiness.md). Preserve criteria references, workflow/evidence mappings, gap visibility, operational reports and traceable evidence packages. Remove the active SAT Evaluation context and its IndicatorDefinition, IndicatorObservation and AssessmentSnapshot design from the proposed domain model.

Reuse existing owners: SAT Interaction owns criterion-source references, correspondence and package manifests; Governance owns local readiness requirements and evidence links; operational contexts own facts/documents; Data Quality owns completeness findings; Analytics owns derived reports; Work Queue owns follow-up routing. No readiness component can rewrite source facts or grant broader data access.

The first deliverable is a criterion-to-work/evidence design checklist, not a generalized runtime rules engine. These ownership concepts do not mandate new tables or a separate module; existing operational workflows and documentation can satisfy the initial need.

Evidence presence and completeness do not imply a pass, score, quality ranking, certification, or official assessment outcome. A released evidence package preserves what was shared; it is not an assessment snapshot or a scoring close event.

## Alternatives considered

- Remove all criterion references: rejected because the user wants normal operations to create useful assessment evidence without re-entry.
- Build an integrated scoring and assessment workflow: rejected because it is outside the user's product purpose.
- Keep an ungoverned document folder: rejected because it loses source ownership, version linkage, completeness visibility and scoped disclosure.

## Consequences

README, roadmap, module contracts, data dictionary, quality/security/privacy rules, test plans and checklist topics must consistently describe management and evidence readiness. Historical commits and prior issue/PR text remain evidence of the earlier proposal, not active scoring requirements; current scope notes link here. No existing audit finding is silently closed or marked remediated by this correction.

The technology proposals and no-feature/no-scaffold/no-migration/no-self-merge limits remain unchanged. Software-review governance and branch-protection settings are a separate matter and are not weakened by this product-scope decision. An assessor is not automatically a system user, software reviewer, or permission role.

## Verification and revisit

Repository checks should detect reintroduction of a dedicated scoring module/entity into the active domain and preserve criterion/evidence ownership. Future feature tests must prove versioned evidence linkage, gap visibility, authorization, accurate management reporting and package integrity without assessment verdicts.

Any future scoring, certification or assessor workflow requires a new explicit user authorization and a separate scope decision; it must not be inferred from a criterion document.

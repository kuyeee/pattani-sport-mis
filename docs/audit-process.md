# Audit Process

## Principles

- Independence is about objective review and freedom to report evidence, not job title or ability to code.
- Scope reviews narrowly enough to finish and verify.
- Separate observations, assumptions, risk judgments, and recommendations.
- Do not disclose attack-enabling security information publicly.
- **An audit finding is not closed merely because code was changed. Verification or a regression test must demonstrate that remediation works and did not break the protected property.**

## Process

### 1. Select scope

Open an audit-review issue. Identify the architecture/data/security/privacy/quality question, affected files or contracts, period, exclusions, reviewer independence, and expected output.

### 2. Gather evidence

Collect current specifications, decisions, schemas/contracts, synthetic test results, lineage, and prior findings. Record revision identifiers. Never copy production secrets or PII into evidence.

### 3. Review

Evaluate the agreed questions against documented requirements and abuse cases. Test negative and boundary cases where safely possible. Distinguish missing evidence from a confirmed defect.

### 4. Record findings

Create one bounded record per finding or a review report linked to bounded remediation items. Include affected component, evidence, expected and observed property, risk, and verification recommendation. Use private vulnerability reporting when details could facilitate attack.

### 5. Classify severity

Use `Critical`, `High`, `Medium`, `Low`, or `Informational` from `CONTRIBUTING.md`. Data-quality findings also follow the close-gate rules in `data-quality-assurance.md`. Record likelihood, impact, scope, and rationale rather than relying on the label alone.

### 6. Create remediation tasks

Assign an owner and acceptance evidence. Separate unrelated fixes. Define whether the finding blocks merge, release, publication, import promotion, or evidence-package release. Record accepted residual risk and authority explicitly.

### 7. Implement fixes

Use a pull request linked to the finding. Preserve history, avoid broad unrelated change, update contracts/documents, and add the agreed tests. A fix author must not mark their own critical finding verified without independent re-review.

### 8. Regression test

Demonstrate that the original failure is prevented or detected and that neighboring permissions, data integrity, history, and workflows still hold. Use synthetic data and retain safe test evidence.

### 9. Re-review

The reviewer or another qualified independent reviewer checks the implementation, test relevance, and residual risk against the original evidence. If evidence is insufficient, return the item to remediation.

### 10. Close

Record verification revision, reviewer, date, evidence, final severity, and residual-risk disposition. Update `AUDIT.md`. Close linked issues only after required remediation is `Verified` or a maintainer has explicitly accepted residual risk under governance.

## Audit outputs

A completed review produces a scoped issue, evidence references, findings with severity, linked remediation work, regression evidence, re-review result, and updated matrix status. A review with no findings still records what was examined and limitations.

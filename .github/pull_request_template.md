## Summary

Describe the problem, bounded change, and intended outcome.

## References

Link the issue, audit item, decision record, and relevant specification.

## Impact checklist

- [ ] Architecture impact assessed and documented
- [ ] Database impact assessed and documented
- [ ] Security impact assessed and documented
- [ ] Privacy impact assessed and documented
- [ ] Data-quality impact assessed and documented
- [ ] Migration impact assessed and documented
- [ ] API impact assessed and documented
- [ ] Staff workload impact assessed and documented
- [ ] Tests added or a reason recorded when tests are not applicable
- [ ] Known limitations documented
- [ ] Audit required decision recorded, with reviewer/scope when applicable

Use `No impact` or `Not applicable` with a short reason; do not leave an affected area implicit.

## Architecture and data questions

### Does this PR create a new source of truth?

Answer yes/no and identify the canonical owner or explain why no new source is created.

### Does this PR duplicate existing canonical data?

Answer yes/no. If yes, explain projection/cache authority, versioning, refresh, and drift detection.

### Does this PR introduce manual data entry that could be automated?

Answer yes/no and explain workload, validation, exception, and automation tradeoffs.

### Does this PR change authorization scope?

Answer yes/no and describe roles, organizations, objects, fields, state transitions, and negative tests.

### Does this PR affect criteria-informed work or evidence readiness?

Answer yes/no and identify criterion/source edition, workflow/evidence mapping owner, period/population, gaps/exclusions, source revisions, scoped reports/package manifests, and regression evidence. Confirm that evidence presence/completeness is not an assessment score, pass/fail verdict, or certification.

## Verification

List commands and results. Include permission, migration, data-quality, readiness/report, package-integrity, and staff-touch tests where relevant.

## Independent review

State whether independent review is required under `AGENTS.md`. If not required, explain the decision. If required, identify scope, reviewer, findings, remediation, and re-review status.

## Public repository safety

- [ ] No secrets, credentials, `.env`, backups, database dumps, production configuration, or real PII included
- [ ] Fixtures and examples are clearly synthetic
- [ ] Repository safety scan passed

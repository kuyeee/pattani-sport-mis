# Repository Instructions for Agents and Contributors

These rules apply throughout the repository.

## Project boundary

- Treat Pattani Sport MIS as a greenfield system independent from the legacy `pattanisport` application.
- Do not connect to, inspect, migrate, mutate, or depend on the legacy production runtime or database.
- GitHub is for source control, issues, pull requests, review, documentation, and contributor collaboration. GitHub Actions must not become the MIS runtime or a business-process engine.
- Do not implement feature areas beyond the scope explicitly authorized for the current change.
- Design an assessment-ready internal management system: criteria inform ordinary workflows, records, evidence gaps, and reporting. Do not implement assessment scoring, verdicts, certification, or an assessor portal without new explicit user authorization. Follow `docs/assessment-readiness.md`.

## Public repository safety

- Never commit secrets, credentials, `.env` files, private keys, backups, database dumps, production configuration, or real PII.
- Use only clearly synthetic fixtures. Synthetic identities must not resemble known real members or athletes.
- Preserve the separation between internal operational data, public projections, and derived readiness/report data.
- Stop and remove sensitive material before committing. Report the category and location without repeating the sensitive value.

## Source-of-truth and data rules

- Declare the canonical owner for every entity and field.
- Do not duplicate canonical data to make a workflow convenient; use references or an explicit, versioned projection.
- Keep raw facts immutable where practicable. Corrections must be attributable and history-preserving.
- Derived management aggregates/readiness findings must record source lineage, definition/requirement version, population, period, exclusions, and rounding where applicable. Released evidence packages must preserve source revisions and manifest identity; neither completeness nor release proves criterion compliance.
- Schema changes require constraints, safe migrations, rollback or forward-recovery notes, and tests.

## Architecture review rule

Before merging a feature or change involving **Identity, Authorization, Database migration, Finance, Welfare, Official competition results, QR credentials, Criteria-to-evidence mappings, or Released evidence packages**, the author and maintainer must explicitly decide whether independent review is required and record that decision in the pull request.

Critical security or data-integrity changes must not be merged without independent review. The sole exception is an emergency remediation needed to reduce an active risk; it must have a documented reason, the smallest safe change, and a mandatory post-merge independent review.

## Change quality

- Keep changes scoped and document known limitations.
- Add proportionate tests for permissions, data quality, migrations, readiness/report logic, and regressions.
- Update architecture, domain, data dictionary, privacy, security, and decision records when contracts change.
- An audit finding is not closed by a code change alone; verification or a regression test must demonstrate remediation.

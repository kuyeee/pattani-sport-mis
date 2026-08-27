# Independent Reviewer Guide

## Project purpose

Pattani Sport MIS is a greenfield system intended to support sports-association operations and auditable quality assessment. It is independent from the legacy `pattanisport` system. The current repository contains specifications and repository safeguards, not production features or real operational data.

## Architecture in five minutes

- Identity/Registry owns persons and organizations.
- Operational contexts own memberships, participation, registrations, governance, and verified results.
- Evaluation reads approved facts through versioned semantic definitions and produces derived indicators.
- Assessment close creates an immutable snapshot with lineage and rules.
- Public output comes from explicit, minimized projections.
- Audit evidence is append-oriented and cannot replace canonical business facts.

Read `docs/architecture.md`, `docs/domain-model.md`, and `docs/data-dictionary.md` for the baseline model.

## Source-of-truth and canonical-data principle

Each entity and field has one canonical owner. Other contexts reference that owner or create an explicitly versioned projection. A duplicated name, status, result, or score must not silently become a competing source. Review convenient copies especially carefully: ask who owns them, how they refresh, how drift is detected, and whether a reference would be safer.

## Operational versus derived data

Operational facts describe what was recorded and verified: affiliation, participation, or an official result. Derived data interprets facts under a versioned population, eligibility, exclusion, aggregation, rounding, and scoring rule. Evaluation may not rewrite operational facts. A reviewer must be able to traverse from score to semantic/rule versions, exclusions, canonical facts, and safe source evidence.

## Public repository privacy boundary

Only source, documentation, and clearly synthetic fixtures belong here. Do not paste real names, contacts, national identifiers, credentials, database extracts, production logs, screenshots containing PII, or confidential assessment evidence into an issue or pull request. Redact metadata as well as visible content.

## How to review

1. Choose or open a bounded `audit` issue using the audit-review template.
2. Declare scope, evidence, assumptions, exclusions, and any conflict of interest.
3. Select relevant rows in `AUDIT.md` and threats/quality rules.
4. Compare contracts and invariants across documents; look for competing sources, missing scope checks, mutable history, untraceable derivations, unsafe staff workload, and absent negative tests.
5. Record evidence with file/revision references and safe synthetic examples.
6. Produce findings or a no-findings conclusion with limitations.
7. Re-review remediation and update the audit matrix only when evidence supports the status.

You do not need to write code. Domain, data, privacy, security, accessibility, quality, test, and documentation reviews are all first-class contributions.

## How to file a finding

Use the public audit-finding template only for non-confidential findings. State the required property, observed evidence, consequence, severity rationale, suggested outcome, and regression test. Avoid overstating certainty. Link related rules and decisions.

If a finding could reveal authentication/authorization bypass, cross-club leakage, PII/secrets, injection, code execution, forgery, privilege escalation, or another practical attack path, stop and follow `SECURITY.md` through private vulnerability reporting.

## What not to disclose publicly

- attack steps or working exploit material;
- credentials, tokens, private keys, internal addresses, or sensitive configuration;
- real personal, membership, athlete, welfare, finance, or governance data;
- unredacted imports, database dumps, logs, screenshots, or backups; and
- security evidence whose combination would materially lower the effort needed to attack a system.

When uncertain, describe the topic privately first. Public remediation issues can be created later with a safely reduced description.

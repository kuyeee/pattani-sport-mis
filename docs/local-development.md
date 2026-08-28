# Local Development Specification

- **Status:** Proposed
- **Scope:** Safe and repeatable contributor environment before a framework is selected

This document intentionally contains no framework-specific installation, scaffold, or application command. It defines the contract that the accepted stack must satisfy.

## Isolation and safety

- Use a separate workspace for Pattani Sport MIS. Do not place it inside or connect it to a legacy `pattanisport` checkout, runtime, database, upload directory, or backup location.
- Use a local database only. Local services must not accept production connection strings or credentials.
- Never copy real member, athlete, staff, club-contact, finance, welfare, import, log, or assessment data into local development.
- Use only clearly synthetic fixtures created for documented test cases.
- Commit `.env.example` only when a stack is selected. It contains safe placeholder names, no usable credential, no private host, and documentation for each variable.
- Actual `.env` files, credentials, database files/dumps, uploads, exports, backups, and logs remain ignored and untracked.

## Repeatable setup contract

The accepted application ADR and implementation bootstrap must provide one documented path that:

1. verifies supported runtime/tool versions;
2. installs dependencies from a committed lock file;
3. creates local configuration from safe examples without generating committed secrets;
4. starts or connects only to explicitly local dependencies;
5. creates the schema through ordered migrations;
6. loads deterministic synthetic reference/test data;
7. runs health and policy checks; and
8. reports actionable failures without printing secrets.

A new contributor should not need undocumented global packages, access to a maintainer's machine, production credentials, or a private dataset.

## Repeatable test command

Until an application stack is selected, the documentation-policy baseline is:

```text
python -m unittest discover -s tests -v
python scripts/check_public_repo_safety.py
git diff --check
```

The accepted stack must introduce a single repository-level test entry point that is OS-portable where practicable and delegates to pinned tools. Documentation lists optional targeted test commands, but pull requests report the canonical command and result.

## Seed and reset capability

Local setup must provide an explicit, bounded reset that affects only the verified local MIS database/storage. Before destructive reset it confirms environment identity and refuses production-like hosts/configuration. Reset then:

- removes only local generated state;
- recreates schema through migrations;
- loads deterministic synthetic fixtures;
- clears/rebuilds derived read models safely; and
- leaves source-controlled files untouched.

Seed data must be idempotent or reset-first by documented design. No seed may assert a manual SAT score or bypass canonical validation to create a misleading “valid” state.

## Local services and workers

If the accepted design needs a queue/cache/object store/mail sink, local equivalents must be isolated, disposable, version-pinned, and documented. A local runtime worker is supervised with visible failure/retry behavior. GitHub Actions is not a local or production business worker.

External messages, payments, notifications, or submissions use local fakes/sinks by default so development cannot contact real people or authorities.

## Configuration rules

- Configuration has explicit local/test/staging/production separation.
- Secrets are injected at runtime from an approved local mechanism and never committed.
- Safe defaults bind locally and deny external access where possible.
- Test commands create isolated databases/namespaces and clean them predictably.
- Logs redact secrets/tokens and minimize synthetic PII-shaped values.
- Time zone, locale, clock, and fiscal-period assumptions are explicit and testable.

## Contributor verification checklist

- [ ] Workspace is independent from the legacy system.
- [ ] No production endpoint, credential, data file, or mounted directory is configured.
- [ ] Only synthetic fixtures are present.
- [ ] Setup succeeds from a clean checkout using documented supported versions.
- [ ] Canonical test command passes twice without hidden manual cleanup.
- [ ] Seed/reset affects only the verified local environment and returns the same result.
- [ ] Repository safety scan and `git diff --check` pass.

## Open questions before implementation

- Supported operating systems and whether a container-based option is required.
- Available runtimes/database versions and local orchestration tool.
- Standard secret injection method for local and deployed environments.
- Local worker/cache/mail/object-store needs after representative workflow design.
- Target setup time and support owner for contributor onboarding.

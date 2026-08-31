# Local Development Specification

- **Status:** Proposed and not yet reproducible
- **Scope:** Safe contributor contract for the M0.2 Laravel/PostgreSQL selection
- **Non-goal:** This document does not add a framework, container, environment, schema, seed, or command scaffold

## Canonical setup direction

The future bootstrap will provide a compose-specification development environment using pinned OCI image digests. Application tools run inside the development container so PHP extensions, Composer, Node, and PostgreSQL client versions do not depend on a contributor's globally installed packages.

The intended supported host paths are:

- current security-supported 64-bit Windows with WSL2;
- current security-supported macOS on Intel or Apple silicon where selected images support it; and
- a current security-supported 64-bit Linux distribution.

Each path requires Git, a supported OCI container runtime with a Compose-compatible interface, and sufficient local storage/memory. The exact runtime product/minimum version and multi-architecture image set remain an acceptance gate because none was available on the evidence machine. Native PHP/PostgreSQL setup may be documented later as an optional expert path, but cannot replace the canonical environment or behave differently.

## Pinned tool contract

The future bootstrap records exact patch versions or immutable image digests for:

| Tool | Required line | Purpose |
| --- | --- | --- |
| PHP | 8.5.x | Web, CLI, migrations, and tests |
| Laravel | 13.x | Application framework |
| Composer | 2.x | Locked PHP dependencies and repository commands |
| PostgreSQL/server/client | 18.x | Canonical local/test database and database tooling |
| Node.js | 24 LTS | Assets and browser tests only |
| npm | Pinned with the Node toolchain | Locked development dependencies |
| Python | 3.11 or newer until replaced | Existing repository policy/safety tests |
| Git | Supported current release | Source control and diff checks |

Install application dependencies only from committed Composer/npm lockfiles. Clean setup runs Composer platform verification and lockfile validation. No undocumented global PHP, Composer, npm, framework CLI, database, or test package is allowed.

## Isolation and safety

- Keep Pattani Sport MIS separate from any legacy `pattanisport` checkout, runtime, database, upload path, backup, network, or credential.
- Local services bind to loopback or an isolated container network and use disposable local volumes with project-specific names.
- Refuse a configuration whose environment is not explicitly `local`/`testing`, whose database host is outside the approved local service network/loopback, or whose destructive target does not match the generated local project identity.
- Never copy real member, athlete, staff, club, contact, finance, welfare, import, log, credential, or assessment data into development.
- Use only deterministic clearly synthetic fixtures. Local email and notifications go to a sink; outbound delivery is disabled.
- Actual environment files, credentials, database files/dumps, uploads, exports, backups, logs, and generated secrets stay ignored and untracked.

## Local service topology

The smallest default profile contains:

- an application development container with PHP/Composer and the pinned Node build tools; and
- PostgreSQL 18 with a disposable local-only volume and distinct application/test identities.

Optional profiles may add a supervised Laravel worker, scheduler exercise, and local mail sink. They are activated only for a test that needs them. Redis, object storage, external identity, SMS, payment, and other network services are not baseline dependencies.

The application must be usable without an asynchronous worker until a workflow explicitly adopts one. When a worker is tested, failures, retries, idempotency, and dead jobs are visible and use synthetic work only.

## Configuration example contract

A separately authorized scaffold must commit a safe `.env.example` that:

- contains only non-secret placeholder/local values and documents every variable;
- defaults to local/test mode, debug appropriate only to local use, loopback application URL, local PostgreSQL service, and external delivery disabled;
- leaves encryption keys, passwords, tokens, production hosts, provider account names, and private endpoints blank or clearly unusable;
- separates web, migration, test, worker, and optional service settings;
- declares time zone/locale/display behavior while storing instants in UTC; and
- cannot be mistaken for production configuration.

Setup copies or derives a local untracked file and generates local-only secrets without printing or committing them. It never downloads configuration or data from production.

## Future command contract

Once bootstrap is separately authorized, these repository-level Composer contracts will be implemented:

| Command | Required behavior |
| --- | --- |
| `composer setup` | Validate host/container versions, install locked dependencies, create safe local config, start only local services, migrate an empty local database, load deterministic synthetic reference data, and run health/policy checks |
| `composer test` | Run the canonical suites in [test-architecture.md](test-architecture.md) with deterministic exit status |
| `composer reset-local` | Verify the exact local environment/volume/database identity, destroy only generated local state, migrate from empty, load the same synthetic data, and verify health |

These command names are specifications, not current runnable commands. Until the scaffold is authorized, repository-documentation checks remain:

```text
python -m unittest discover -s tests -v
python scripts/check_public_repo_safety.py
git diff --check
```

## Seed and reset requirements

- Reset refuses non-local environments, non-loopback/unapproved hosts, ambiguous project names, mounted external paths, and any database not marked by the bootstrap as disposable.
- The reset target is resolved and shown before destructive action; no broad path, user directory, repository root, or unresolved variable can be deleted.
- It removes only named generated containers/volumes/state, recreates schema through ordered migrations, loads deterministic idempotent/reset-first synthetic fixtures, and leaves source files unchanged.
- Fixtures contain at least Synthetic Club Amber and Synthetic Club Violet for authorization isolation, but no real-looking person/contact identifiers.
- Seeds never fabricate authoritative SAT criteria, assessment scores/verdicts, official competition results, finance/welfare decisions, or a bypassed “valid” canonical state. Synthetic readiness examples demonstrate missing/linked evidence only; they do not invent real criteria.

## Clean-checkout acceptance exercise

For each supported host path, two reviewers or two clean environments must record:

1. host OS/architecture and container/Git versions;
2. clean clone at the reviewed source revision;
3. verification that no legacy or production endpoint/path/credential is present;
4. successful locked setup with only synthetic data;
5. `composer test` passing twice without manual cleanup;
6. reset acting only on the verified local target and reproducing the same schema/fixture identity;
7. worker/mail profile behavior if included;
8. setup duration, resource use, failures, and required documentation corrections; and
9. repository safety scan and `git diff --check` passing with a clean working tree.

Logs and public evidence redact local usernames/paths, secrets, network identifiers, and fixture payloads.

## Troubleshooting contract

The future setup checks must identify missing/unsupported runtime versions, unavailable virtualization, unsupported image architecture, occupied local ports, file-permission/path issues, insufficient volume space, database health/version mismatch, lockfile drift, stale test state, and accidentally configured outbound services. Diagnostics name the failed check and documented remedy without echoing secrets. Never suggest disabling TLS, weakening grants, using production credentials, deleting broad paths, or bypassing migrations to make setup pass. Unresolved failures become setup issues with sanitized versions/exit codes; the onboarding owner and target setup time must be agreed before acceptance.

## Current verification status

On 2026-08-28 the evidence workstation had Windows 11, Node.js 22, npm 10, Python 3.11, and Git 2.55. PHP, Composer, Docker/Podman, and `psql` were unavailable. Node also did not match the proposed Node 24 line. No clean setup, reset, application test, PostgreSQL test, worker, backup, or restore was therefore attempted.

The missing container selection/version, multi-architecture check, bootstrap implementation, and two clean runs prevent this specification and Issue #18 from being treated as verified or complete.

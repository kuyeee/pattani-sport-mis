# M0.2 Technology and Runtime Decision

- **Status:** Proposed
- **Evidence date:** 2026-08-28
- **Documentation recheck:** 2026-08-31; no runtime validation claimed
- **Scope:** Issues #12, #13, #17, #18, #19, and #20
- **Non-goals:** Framework scaffold, feature code, database provisioning or migration, production deployment, or contact with legacy systems

## Product scope clarification

[ADR-0009](decisions/0009-assessment-ready-management-scope.md) records the user-confirmed assessment-ready management boundary. Retain criterion-to-work/evidence mappings, gap visibility and reports; do not implement assessment scores, verdicts or certification. [Assessment readiness](assessment-readiness.md) supplies the contract. This does not change the proposed stack or authorize any feature.

## Outcome

M0.2 selects a coherent target for review and technical validation:

| Concern | Proposed selection | Governing record |
| --- | --- | --- |
| Application | Laravel 13.x on PHP 8.5.x | [ADR-0004](decisions/0004-application-stack-candidate.md) |
| Interface | Server-rendered Blade with progressive enhancement | [ADR-0004](decisions/0004-application-stack-candidate.md) |
| Canonical database | PostgreSQL 18.x | [ADR-0003](decisions/0003-database-candidate.md) |
| Migration tool | Laravel migrator plus reviewed PostgreSQL SQL where required | [ADR-0006](decisions/0006-migration-framework-and-safety.md) |
| Authentication | Provider-neutral account/session adapter; provider selection deferred pending identity/hosting evidence | [ADR-0007](decisions/0007-authentication-and-authorization.md) |
| Authorization | Deny-by-default RBAC plus organization, object, field, state, and purpose policy | [ADR-0007](decisions/0007-authentication-and-authorization.md) |
| Test toolchain | Composer entry point, PHPUnit/Laravel tests, real PostgreSQL, static/security/browser checks | [ADR-0008](decisions/0008-test-toolchain.md) |
| Deployment | Portable Linux OCI artifact; supervised web, worker, and scheduler roles | [ADR-0005](decisions/0005-runtime-deployment-profile.md) |
| Build tooling | Node.js 24 LTS and npm, development/build only | [ADR-0004](decisions/0004-application-stack-candidate.md) |

All selections remain `Proposed`. Under repository governance, database, migration, identity, authorization, and security decisions need explicit independent-review decisions in the pull request. They cannot become accepted merely because their documentation is merged.

## Evidence boundary

The evidence available for this decision is intentionally separated from assumptions:

- upstream support and capability documentation was reviewed on the evidence date;
- the current contributor machine reports Windows 11, Node.js 22, npm 10, Python 3.11, and Git 2.55;
- PHP, Composer, a container runtime, and `psql` were not available during this documentation change;
- no hosting provider, runtime inventory, maintenance owner, recovery objectives, or production connectivity details were supplied; and
- no framework install, container build, migration, worker, backup, restore, or deployment exercise was run.

Consequently, M0.2 defines the target and acceptance gates but does not claim runtime reproducibility. [Local development](local-development.md) records the clean-checkout validation still required.

## Version and maintenance policy

- Pin runtime major/minor lines and dependency resolution in version files and lockfiles when bootstrap is separately authorized.
- Use the newest compatible security-supported patch within PHP 8.5.x, Laravel 13.x, PostgreSQL 18.x, Composer 2, and Node.js 24 LTS after staging verification.
- Do not use an unreviewed floating image tag such as `latest` for a deployed artifact.
- Monitor upstream support dates and security advisories. A release owner must open an upgrade decision before a selected line leaves security support.
- Commit dependency lockfiles; verify platform requirements and dependency audits in the canonical test entry point.
- A major runtime, framework, database, package-manager, or authentication-provider change requires an ADR.

## Operating assumptions to validate

The proposed deployment assumes a supported 64-bit Linux OCI environment can provide:

- an HTTPS reverse proxy with modern TLS and trusted forwarded-header configuration;
- long-running PHP-FPM web processes plus separately supervised CLI worker and scheduler processes;
- private PostgreSQL 18 connectivity with TLS, least-privilege identities, monitored storage, backups, and restore capability;
- runtime secret injection, immutable application artifacts, persistent user-file storage only if later authorized, centralized logs, and health/metrics collection; and
- atomic or controlled application rollout with an explicit migration phase.

These are minimum host acceptance criteria, not a description of an existing service. [The runtime profile](runtime-profile.md) is the inventory form to complete before acceptance.

## Explicit exclusions

- No dependency, source-code, environment, container, CI, schema, seed, or migration scaffold is introduced in M0.2.
- No real identity, club, athlete, production configuration, credential, or production-derived fixture is used.
- No connection to the legacy `pattanisport` runtime or database is allowed.
- GitHub Actions is not a scheduler, queue, runtime, assessment engine, or holder of operational data.
- Redis, a message broker, microservices, a public API, a SPA, PWA/offline writes, and provider-specific services require separate evidence and authorization.

## Acceptance gates

M0.2 can move from `Proposed` only when all applicable reviewers verify:

1. the completed hosting and ownership inventory;
2. two clean-checkout setup and canonical-test runs on each supported contributor path;
3. the synthetic application/database/runtime spike required by ADR-0003 and ADR-0004;
4. migration locking, failure, forward-recovery, backup, restore, and recovery evidence;
5. the two-club authorization matrix, privileged MFA/recovery/session design, and audit behavior;
6. accessibility and responsive staff-journey evidence;
7. dependency/container security audit and patch process;
8. portability and provider-exit evidence; and
9. the required independent-review decision recorded in the pull request.

An unmet gate is reported as an open limitation; it is not converted into a passing checkbox.

[The non-feature validation plan](m0-validation-plan.md) defines comparable exercises and evidence for a later separately authorized spike. No exercise in that plan has run in this change. Issues #12, #13, #17, #18, #19, and #20 remain open until their review/evidence requirements are satisfied.

[The author verification record](m0-2-verification.md) separates the repository checks actually performed from runtime evidence and independent review still required.

## Deliverables by issue

| Issue | M0.2 evidence |
| --- | --- |
| #12 Choose application stack | [ADR-0004](decisions/0004-application-stack-candidate.md), [runtime profile](runtime-profile.md) |
| #13 Select database engine | [ADR-0003](decisions/0003-database-candidate.md), [migration safety](migration-safety.md) |
| #17 Migration policy/tool | [ADR-0006](decisions/0006-migration-framework-and-safety.md), [migration safety](migration-safety.md) |
| #18 Local development | [local development specification](local-development.md), [runtime profile](runtime-profile.md) |
| #19 Authentication/authorization | [ADR-0007](decisions/0007-authentication-and-authorization.md), [authentication and authorization](authentication-authorization.md) |
| #20 Test architecture | [ADR-0008](decisions/0008-test-toolchain.md), [test architecture](test-architecture.md) |

## Primary upstream references

- [Laravel 13 release notes](https://laravel.com/framework/docs/13.x/releases)
- [PHP supported versions](https://www.php.net/supported-versions.php)
- [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning/)
- [Composer lockfile guidance](https://getcomposer.org/doc/01-basic-usage.md)
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
- [NIST SP 800-63B-4 authentication guidance](https://pages.nist.gov/800-63-4/sp800-63b.html)

# ADR-0004: Laravel server-first application stack

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Laravel 13 on PHP 8.5 with a server-rendered, progressively enhanced interface
- **Required review:** Independent architecture, security, testing, operations, accessibility, and contributor-experience review

## Context

The first implementation is a modular monolith for governed, form- and workflow-heavy operations. It needs conventional HTTP security controls, transactions, migrations, authorization policies, background-work support, tests, and a responsive interface without introducing separate API and browser runtimes by default.

No framework spike or production-host validation has been completed. This ADR selects the target for that validation and does not authorize scaffolding or a domain feature.

## Decision

Select this proposed baseline:

- Laravel 13.x at the latest compatible patch release;
- PHP 8.5.x at the latest security-supported patch release;
- Composer 2 with committed `composer.lock` and platform requirements;
- Blade-rendered semantic HTML as the default interface, with small progressive enhancements when a tested staff journey needs them;
- PostgreSQL 18 as selected by [ADR-0003](0003-database-candidate.md);
- Node.js 24 LTS and npm only for pinned asset, browser-test, and development tooling—not as the production application runtime; and
- a portable Linux OCI image/process contract described in [the runtime profile](../runtime-profile.md).

Laravel 13 was released on 2026-03-17, supports PHP 8.3–8.5, and lists security fixes through 2028-03-17. PHP 8.5 has upstream security support through 2029-12-31. Node.js 24 is an LTS line used here only for build tooling. Patch levels are updated deliberately from lockfiles and verified before deployment rather than frozen to the evidence-date patch forever.

The server remains authoritative for validation, authorization, state transitions, and data integrity. A full SPA, public application API, Redis, search service, object store, and message broker are not baseline components. Each requires measured need and a reviewed decision.

## Why this stack

- One opinionated application framework covers HTTP, policies, sessions, migrations, queues, and testing for a small operating team.
- A server-first interface keeps authentication and authorization in one trusted boundary and fits the expected administrative workflows.
- PHP-FPM behind a reverse proxy has a portable process model, while separate worker and scheduler processes remain available when approved workflows require them.
- Composer lockfiles and framework support windows make dependency state and maintenance responsibility explicit.

Framework conventions do not override module ownership, canonical source-of-truth rules, PostgreSQL constraints, field-level authorization, audit requirements, or independent review.

## Alternatives considered

### NestJS 12 with TypeScript on Node.js 24 LTS

NestJS offers strong module and type tooling and remains a credible alternative. It was not selected for the baseline because it would also require choosing and governing a separate ORM/migration stack and frontend rendering approach, increasing the number of foundational choices before domain implementation. Reconsider if maintainer proficiency or verified hosting strongly favors long-running Node.js services.

### Django 5.2 LTS with Python 3.13

Django offers mature forms, ORM, migrations, authorization, and tests. The supported 5.2 LTS line is a comparison target for its maintenance horizon, not a claim that it is the newest Django release. It was not selected because the proposed Laravel approach integrates the web and optional queue/scheduler conventions in one framework, while the comparable Django worker/deployment conventions still need selection. This is a provisional design judgment, not evidence of superior performance or team familiarity. Reconsider if maintainer capability, approved data workflows, or hosting evidence favors Python.

### Full single-page application

A standalone SPA is rejected as the default because it adds an API/authentication/client-state surface without evidence that M0 workflows need it. Targeted progressive enhancement can be adopted behind server-owned commands and accessible fallbacks.

## Operational consequences

- Web, worker, and scheduler are distinct supervised process roles built from the same immutable artifact.
- Background work runs only in an approved MIS environment. GitHub Actions may validate source changes but cannot run operational jobs.
- A database-backed queue may be the first durable queue if asynchronous work is later authorized. No queue is enabled merely because Laravel supports one, and Redis is not required without measured need.
- Dependency audits, supported-version monitoring, and patch ownership are release responsibilities.
- Application and database migrations are deliberate deployment steps, never implicit web-start behavior.

## Evidence still required before acceptance

- actual host OS, architecture, PHP/extension, process-supervisor, worker, scheduler, TLS, storage, network, database, backup, monitoring, and deployment constraints;
- named application, runtime, dependency, and incident owners;
- a clean locked install and canonical test command on the supported contributor platforms;
- a synthetic spike covering database constraints/concurrency, authorization, audit, migration failure/recovery, supervised work, accessible responsive forms, backup, restore, and deployment;
- dependency and container vulnerability review; and
- independent review recorded in the pull request.

## References

- [Laravel 13 release notes and support policy](https://laravel.com/framework/docs/13.x/releases)
- [Laravel deployment documentation](https://laravel.com/framework/docs/13.x/deployment)
- [Laravel frontend documentation](https://laravel.com/framework/docs/13.x/frontend)
- [Laravel queue documentation](https://laravel.com/framework/docs/13.x/queues)
- [PHP supported versions](https://www.php.net/supported-versions.php)
- [Composer basic usage and lockfiles](https://getcomposer.org/doc/01-basic-usage.md)
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
- [NestJS 12 runtime and CLI migration guide](https://docs.nestjs.com/migration-guide)
- [Django supported release lines](https://www.djangoproject.com/download/)
- [M0 non-feature validation plan](../m0-validation-plan.md)

## Revisit conditions

Revisit if the approved host cannot operate the process model, maintainers cannot support the stack, representative accessibility or workflow tests fail, or a different stack materially lowers verified risk. A change requires a superseding ADR and a migration/portability plan.

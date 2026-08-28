# ADR-0004: Application stack candidate

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Open—evaluate maintained, opinionated PHP, TypeScript, and Python candidates
- **Required review:** Architecture, security, testing, operations, accessibility, and contributor experience

## Context

The initial modular monolith needs strong web security defaults, database migrations, transactions, authorization, background work, testing, and a responsive staff interface. Current hosting constraints and maintainer proficiency are unknown. No framework scaffold may be committed before this decision is accepted.

## Candidates

The named examples are evaluation anchors, not selections. Exact supported versions and dependency policies are required in the final decision.

| Candidate | Advantages | Risks | Operational burden | Testing support | Contributor accessibility | Deployment considerations |
| --- | --- | --- | --- | --- | --- | --- |
| Modern PHP framework (for example, Laravel or Symfony) with server-rendered/hybrid UI | Opinionated web stack, mature validation/auth/migration/job ecosystems, conventional hosting options, productive form workflows | Framework conventions can hide cross-module coupling; worker availability and dependency discipline must be verified | Often low for web requests; workers, scheduler, cache, and deployment atomics still need supervision | Mature unit, feature, HTTP, database, queue, and browser tooling | Good for contributors familiar with common web hosting; PHP/extensions and package versions must be scripted | May fit shared/VPS/managed PHP hosting; confirm process workers, CLI, storage, TLS, and zero/low-downtime migration support |
| Node.js + TypeScript framework (for example, NestJS) with server-rendered or hybrid frontend | Shared language across client/server, strong type tooling, explicit modules/dependency injection, broad contributor ecosystem | Large dependency graph, runtime validation still required, ORM/migration choice can fragment conventions | Requires supported Node runtime, process supervisor, build artifacts, worker strategy, and dependency patching | Mature unit, contract, HTTP, integration, browser, and type-check tooling | Good for TypeScript contributors; setup must pin runtime/package manager and avoid frontend complexity by default | Confirm long-running processes, memory, build pipeline, reverse proxy, persistent storage, and runtime worker support |
| Python framework (for example, Django) with server-rendered/hybrid UI | Mature security and ORM/migration conventions, strong admin/form/testing ecosystem, close fit with future data-quality tooling | Team may overuse framework admin for unsafe workflows; async/worker choices and typing policy require discipline | Requires Python service/process manager, static assets, worker choice, dependency/environment management | Mature unit, property, database, HTTP, browser, and data-quality testing | Good for backend/data contributors; native/system dependencies and environments must be repeatable | Confirm WSGI/ASGI hosting, process supervisor, build/dependency support, static/media handling, and worker operation |

## Evaluation requirements

Each candidate spike must demonstrate, using synthetic data only:

- repeatable clean local setup and one test command;
- module dependency enforcement approach;
- one transaction with database constraints and concurrency behavior;
- migration forward test and documented recovery;
- organization/object/field authorization test pattern;
- audited high-risk command pattern without logging secrets or PII;
- local runtime worker with retry/idempotency behavior;
- responsive accessible form and error behavior;
- dependency/security update workflow; and
- deploy, backup, restore, and rollback/recovery compatibility with the actual host.

## Risks common to all candidates

- A framework cannot replace domain boundaries or database constraints.
- Generated defaults may expose fields, permit mass assignment, or create competing sources of truth.
- Authentication packages do not define organization and field authorization.
- An ORM does not remove the need to understand transactions, indexes, migrations, and query scope.
- An easy local setup may hide production worker, storage, backup, or TLS limitations.

## Open questions

- Which stacks can current maintainers operate, patch, and debug?
- Which runtimes and persistent processes does hosting support?
- Is server-rendered or hybrid interaction sufficient for priority staff journeys?
- Which authentication integration is required?
- What dependency update and supported-version policy can be sustained?

## Decision rule

Accept one stack only after hosting evidence and comparable spikes are reviewed. Record rejected alternatives, version/runtime choices, operational owner, frontend approach, data layer, migration tool, worker model, and portability plan in a superseding accepted decision.

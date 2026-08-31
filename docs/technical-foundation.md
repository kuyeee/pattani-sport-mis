# M0.1 Technical Foundation Specification

- **Status:** Proposed; technology candidates advanced by M0.2
- **Milestone:** [M0 Foundation](https://github.com/kuyeee/pattani-sport-mis/milestone/1)
- **Scope:** Technical architecture and decision criteria before domain implementation
- **Non-goals:** Framework scaffold, database migration, feature implementation, production deployment, or operational data processing

## Purpose

M0.1 defines the smallest technical foundation needed to make later implementation choices reviewable. It deliberately leaves the application stack and database engine open until hosting constraints, maintainer capability, and representative technical spikes provide evidence.

## M0.2 successor decision

[M0.2 Technology and Runtime Decision](technology-runtime.md) now proposes Laravel 13/PHP 8.5, PostgreSQL 18, a server-first interface, an OCI/Linux process contract, Laravel migrations, provider-neutral session authentication with contextual authorization, and a Composer-led test architecture. ADRs 0003–0008 contain the decisions and alternatives. Credential-provider selection remains deferred pending hosting and identity evidence.

These selections remain `Proposed`, not `Accepted`: no hosting inventory or representative application/database/runtime spike is available, and the current evidence workstation lacks PHP, Composer, PostgreSQL tooling, and a container runtime. M0.2 narrows the target for validation; it does not waive the decision gates below or authorize scaffolding, migrations, features, or production deployment.

The user-confirmed boundary in [assessment-readiness.md](assessment-readiness.md) uses criteria to inform work and evidence readiness, not a scoring engine. Earlier references to internal assessment calculations/close are replaced by [ADR-0009](decisions/0009-assessment-ready-management-scope.md).

## Project model

Pattani Sport MIS is a **greenfield standalone MIS**. It has an independent runtime, database, deployment lifecycle, credentials, backups, and operating procedures. It must not connect to or mutate the legacy `pattanisport` production runtime or database.

The public GitHub repository is for source code, issues, pull requests, documentation, tests, and peer review. Repository automation may validate repository changes, but GitHub Actions must not act as an MIS runtime, scheduler, queue worker, evidence-export processor, or other business-process engine.

Deployment must be repeatable outside GitHub and must separate local, test, staging, and production configuration. No production design is approved by this specification.

## Architecture style

### Proposed direction: modular monolith first

Start with one deployable application organized into explicit bounded-context modules and one canonical transactional database. Modules expose contracts rather than sharing ungoverned implementation details. Cross-context operations use a public command or an owned service; cross-context reads use an approved contract or semantic projection.

A modular monolith fits a small operational team and a domain model that is still being discovered because it offers:

- one deployment and operational surface;
- straightforward local development and testing;
- simpler transactions for integrity-sensitive workflows;
- less distributed-system failure handling;
- easier refactoring while domain vocabulary stabilizes; and
- lower monitoring, queue, network, and version-management burden.

This is not permission to create a tightly coupled application. Module ownership, stable identifiers, dependency direction, data-access rules, and contract tests must be explicit from the first implementation. Boundaries must permit a future service extraction when scale, security isolation, release cadence, or team ownership provides evidence for it.

### Required characteristics

- Bounded contexts and their ownership follow [module-boundaries.md](module-boundaries.md).
- A single canonical database is used initially, with schema/ownership conventions that prevent arbitrary cross-module writes.
- Canonical entities follow [canonical-core.md](canonical-core.md).
- Context-to-context behavior is expressed through versioned commands, query contracts, and domain events.
- Events are recorded or published by the owning module; consumers must be idempotent when asynchronous delivery is introduced.
- Operational facts and derived/read-model data remain separate.
- No microservice is introduced without measurable need, a data-ownership plan, failure semantics, operational ownership, and an ADR.
- Background work runs in the deployed local/runtime environment, not in GitHub Actions.

“Event-ready” means domain events and idempotency are designed as contracts; it does not require a message broker in M0.

## Technology decision principles

A technology decision must cite current hosting capability, deployment ownership, team proficiency, security maintenance, supported versions, migration tooling, and a representative test. Popularity alone is not sufficient. Any initial choice remains `Proposed` until its ADR is reviewed and accepted.

### Evaluation scale

- **Strong:** naturally supports the criterion with mature, commonly operated tooling.
- **Adequate:** supports the criterion, but requires an explicit convention or moderate operational work.
- **Conditional:** outcome depends materially on hosting, team familiarity, or an additional component.
- **Unknown:** evidence is not yet available for this project.

## Backend candidates

Candidates are evaluated as families. A final decision must name a framework, supported version, runtime, package policy, and deployment model.

| Criterion | Modern PHP framework | Node.js TypeScript framework | Python framework |
| --- | --- | --- | --- |
| Deployment simplicity | Strong on conventional PHP hosting; process workers require host support | Adequate with managed Node/process supervisor; conditional on host | Adequate with WSGI/ASGI service; conditional on host/process manager |
| Maintainability | Strong with opinionated framework conventions | Strong when strict TypeScript/module conventions are enforced | Strong with an opinionated framework and type/checking policy |
| Developer availability | Unknown locally; commonly available in web teams | Unknown locally; broad TypeScript contributor pool | Unknown locally; broad data/backend contributor pool |
| Data integrity | Strong through ORM plus database constraints; discipline still required | Strong through transaction-aware data layer plus database constraints | Strong through ORM/data layer plus database constraints |
| Migration support | Mature in leading frameworks | Mature in leading framework/ORM combinations, but selection matters | Mature in leading full-stack frameworks; varies by lightweight stack |
| Testing ecosystem | Mature unit, integration, HTTP, and database testing | Mature unit, contract, integration, and browser tooling | Mature unit, property, integration, and data-quality tooling |
| Security support | Mature maintained frameworks provide common web protections | Mature maintained frameworks; dependency surface needs active control | Mature maintained frameworks; configuration choice matters |
| Public contributor friendliness | Good when setup is scripted and extension requirements are minimal | Good when Node version/package manager are pinned | Good when Python/runtime dependencies are pinned |
| Current hosting constraints | Unknown; may be favorable on shared PHP hosting | Unknown | Unknown |
| Future portability | Strong with container/process-neutral design | Strong with container/process-neutral design | Strong with WSGI/ASGI and process-neutral design |

**M0.1 evaluation result:** shortlist one maintained opinionated candidate from each family for a small deployment spike. M0.2 subsequently selected Laravel 13/PHP 8.5 as the proposed target; do not scaffold it until the remaining host and review gates are addressed.

## Database candidates

| Criterion | PostgreSQL | MySQL or MariaDB |
| --- | --- | --- |
| Deployment simplicity | Strong on managed/VPS platforms; shared-host availability unknown | Strong and widely hosted; exact MySQL/MariaDB version and feature compatibility matter |
| Maintainability | Strong standards-oriented feature set | Strong with explicit engine, mode, collation, and version policy |
| Developer availability | Unknown locally | Unknown locally; may align with common PHP hosting experience |
| Data integrity | Strong constraints, transactional DDL capabilities, and rich types | Strong with InnoDB and strict configuration; version-specific behavior must be tested |
| Migration support | Mature across all backend candidates | Mature across all backend candidates |
| Testing ecosystem | Strong local/container and CI test support | Strong local/container and CI test support |
| Security support | Mature roles, privileges, transport, and patch ecosystem | Mature roles, privileges, transport, and patch ecosystem |
| Public contributor friendliness | Strong with documented local setup | Strong with documented engine/version and setup |
| Current hosting constraints | Unknown | Unknown; potentially broader low-cost hosting |
| Future portability/analytics | Strong SQL, views, JSON, indexing, windows, and analytics interoperability | Strong common SQL and analytics support; engine/version differences need control |

PostgreSQL 18 is the M0.2 proposed selection; see [ADR-0003](decisions/0003-database-candidate.md). Hosting compatibility, recovery evidence, and operator ownership remain open acceptance gates.

## Frontend candidates

| Criterion | Server-rendered responsive UI | Modern SPA | Hybrid approach |
| --- | --- | --- | --- |
| Deployment simplicity | Strong; one application artifact | Conditional; separate build, API, auth, and caching concerns | Adequate; one base application with targeted client complexity |
| Maintainability | Strong for form/workflow-heavy screens | Strong when a dedicated frontend team and stable API exist | Strong if boundaries for enhanced areas are explicit |
| Developer availability | Depends on backend/template skills | Depends on modern frontend skills | Requires both, but can adopt progressively |
| Data integrity | Strong server command path | Adequate; client state must never become authority | Strong when server remains authoritative |
| Testing ecosystem | Mature HTTP/browser/accessibility tests | Mature component/contract/browser tests | Mature, with a need to test enhanced and fallback behavior |
| Security support | Smaller client/auth surface | Larger API/token/client-state surface | Moderate surface; server policy remains central |
| Contributor friendliness | Strong low-entry path | Strong for frontend specialists but heavier setup | Adequate with documented enhancement conventions |
| Staff/mobile UX | Good for forms if carefully designed | Strong interactive potential | Strong targeted interaction without making every page an SPA |
| Current hosting constraints | Likely favorable, not yet verified | Unknown | Unknown but generally compatible with server-first deployment |
| Future portability | Strong through stable HTTP contracts | Strong through stable APIs | Strong when enhancement layer uses documented APIs |

**M0.2 proposed selection:** use responsive server-rendered Blade with targeted progressive enhancement unless usability evidence shows that a richer client is necessary. The server remains authoritative; this selection still requires accessibility and staff-journey validation.

## Mobile strategy

Use **responsive web first** so staff, club users, and reviewers share one governed application and authorization model. Validate real device constraints, connectivity, camera/scanner needs, accessibility, and staff touch before adding installability or offline behavior.

A PWA may be proposed later if evidence shows material benefit. Offline writes, credential storage, synchronization, conflicts, revocation, and data exposure require a dedicated threat model and ADR. No native mobile or PWA implementation is part of M0.1.

## Queue and background jobs

Background jobs, if later required, run through a worker deployed with the MIS runtime and backed by an approved local/runtime queue mechanism. The design must define ownership, idempotency, retry limit, backoff, dead-letter or exception workflow, visibility, authorization context, and audit correlation.

GitHub Actions must never serve as the business queue or execute registration, import, notification, readiness reporting, evidence export, finance, welfare, or other operational jobs.

## Security baseline

- Authenticate through a maintained mechanism selected by a reviewed ADR.
- Enforce object, organization, field, and state authorization server-side.
- Use least-privilege database and worker identities.
- Keep secrets outside source control and logs.
- Validate and stage hostile imports before canonical promotion.
- Audit high-risk commands, privilege changes, verification, imports, and evidence-package actions.
- Apply the threat model and independent-review rules before implementation.

## Migration baseline

No migration is created in M0.1. The selected tool must provide ordered, reviewable, repeatable migrations; a recorded schema state; deterministic test setup; forward migration tests; and rollback or forward-recovery plans. Destructive or lossy changes require data-impact evidence, backup/restore readiness, and independent review.

## Decision gates

Before accepting an application or database ADR, reviewers need:

1. documented hosting/runtime capabilities and restrictions;
2. named maintenance ownership and supported-version policy;
3. representative install, migration, test, worker, backup, and restore evidence using synthetic data;
4. security and dependency-update approach;
5. accessibility and staff-workflow feasibility;
6. contributor setup time and documentation assessment; and
7. portability/exit plan that avoids provider lock-in.

## Open questions

- What hosting environments, operating systems, process supervisors, database versions, storage, TLS, backup, and monitoring capabilities are available?
- Which technologies can the maintainers operate and patch reliably?
- Is a runtime worker supported continuously, and how is it supervised?
- What recovery objectives and expected data/traffic volumes apply?
- Which authentication integration and identity assurance levels are required?
- Which staff workflows need rich client behavior or offline capability?
- Which authoritative criterion editions and source evidence should inform ordinary workflows, local readiness requirements and scoped reports?

Until these questions have evidence and independent review, the M0.2 selections remain proposed rather than accepted implementation authority.

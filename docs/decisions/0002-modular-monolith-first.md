# ADR-0002: Modular monolith first

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision owners:** Maintainers
- **Required review:** Architecture, database, security, and operations

## Context

Pattani Sport MIS is greenfield, the domain model is still being established, and the likely operational team is small. Many workflows will share canonical identity, organization, sport, and period references and require strong transactional integrity. A distributed architecture would add deployment, network, consistency, observability, and incident-response work before a measurable need exists.

## Decision

Use a **modular monolith as the initial architecture**: one deployable application with explicit bounded-context modules and one canonical transactional database. Modules publish stable commands, query contracts, and domain events. This decision does not select a programming framework or database engine.

## Reasons

- small operational team;
- greenfield project with an evolving domain model;
- shared canonical data;
- simpler integrity-preserving transactions;
- simpler deployment and local development;
- lower operational complexity; and
- clear bounded-context boundaries can be established without network distribution.

## Constraints

- A module must not directly write another module's owned domain data.
- Cross-module writes use a public command or the owning service.
- Shared identifiers come from the canonical core and contain no duplicated mutable facts.
- Derived data and read models remain separate from operational facts.
- Dependencies and contracts are testable and follow an approved direction; cycles require redesign or an ADR.
- Domain events identify completed facts and include stable identity, version, time, and correlation semantics without unnecessary PII.
- The design must permit future extraction through contracts; it must not depend on arbitrary shared-table writes.
- No service extraction occurs without evidence, an ownership plan, failure semantics, data migration, and operational readiness.

## Consequences

Transactions and deployment are simpler, and contributors can run the system with fewer components. Module discipline becomes essential because the database and process do not physically prevent every coupling. Architecture tests, ownership conventions, and review must detect boundary violations.

Some future contexts may need extraction for independent scale, security isolation, availability, or team ownership. Extraction will require a superseding ADR and explicit data/event contracts.

## Alternatives considered

- **Microservices first:** rejected for the initial stage because operational overhead and distributed consistency risk are not justified.
- **Unstructured monolith:** rejected because shared implementation and table writes would undermine canonical ownership and future extraction.
- **Separate applications by feature:** rejected until workflows, ownership, and operational capacity are sufficiently understood.

## Acceptance evidence

- module ownership map approved;
- dependency rules and contract-test strategy approved;
- database ownership convention agreed;
- one representative cross-module command and event modeled with synthetic examples; and
- deployment/worker assumptions validated.

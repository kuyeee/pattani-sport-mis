# Pattani Sport MIS

Pattani Sport MIS is a greenfield management information system for sports-association governance, operational records, and auditable quality assessment. This repository is independent from the legacy `pattanisport` system.

This public repository is for source control, specifications, issues, pull requests, review, and contributor collaboration. It is not a production runtime, a production database, or a business-process engine. Never add real member, athlete, staff, club, welfare, finance, or credential data.

## Current status

The project is establishing its audit baseline and proposed M0.2 technology/runtime decisions. Membership, QR registration, training, competition, finance, welfare, and SAT evaluation features are intentionally not implemented yet.

Start with:

- [Architecture](docs/architecture.md)
- [Domain model](docs/domain-model.md)
- [Data dictionary](docs/data-dictionary.md)
- [Privacy boundary](docs/privacy.md)
- [Security architecture](docs/security.md)
- [M0.1 technical foundation](docs/technical-foundation.md)
- [M0.2 technology and runtime decision](docs/technology-runtime.md)
- [Runtime and deployment profile](docs/runtime-profile.md)
- [Migration safety](docs/migration-safety.md)
- [Authentication and authorization](docs/authentication-authorization.md)
- [M0.2 test architecture](docs/test-architecture.md)
- [Initial module boundaries](docs/module-boundaries.md)
- [Canonical core](docs/canonical-core.md)
- [Testing strategy](docs/testing-strategy.md)
- [Governance](GOVERNANCE.md)
- [Roadmap](ROADMAP.md)

## Core architecture principles

- A canonical record has one declared source of truth.
- Raw operational facts are preserved separately from semantic interpretations and derived indicators.
- Historical records use explicit effective dates; assessment snapshots are immutable.
- Organization scope and field permissions are enforced server-side.
- Public projections are deliberately smaller than internal records.
- Every derived assessment result must be traceable to source facts, rules, and a versioned snapshot.

## Independent Review and Audit

The project welcomes independent review from:

- software architects;
- database engineers;
- security and privacy reviewers;
- data scientists and QA engineers;
- accessibility specialists;
- sports-management specialists; and
- researchers familiar with sports-association quality assessment.

You do not need to implement code to contribute. Reviews of specifications, tests, data models, threat assumptions, indicator definitions, and documented findings are valuable contributions.

Use the central [Audit Matrix](AUDIT.md), follow the [audit process](docs/audit-process.md), and consult the [reviewer guide](docs/reviewer-guide.md). Open or join an [`audit` issue](https://github.com/kuyeee/pattani-sport-mis/issues?q=is%3Aissue+label%3Aaudit) for a bounded review. Security findings that could enable an attack must not be posted publicly; follow [SECURITY.md](SECURITY.md).

## Contributing safely

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) before proposing changes. Only synthetic fixtures may be committed. Do not commit secrets, `.env` files, database dumps, backups, production configuration, or personally identifiable information.

## License

No open-source license has been selected yet. Until maintainers add one, copyright law reserves reuse rights. Contributions are accepted for review under the repository governance process; contributors should raise licensing questions before substantial code contributions.

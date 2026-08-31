# Pattani Sport MIS

Pattani Sport MIS is a greenfield internal management information system for sports-association operations, governance, records, and evidence readiness. Assessment criteria inform workflow and data design so the association can prepare for assessment; the MIS does not calculate assessment scores, issue verdicts, or certify compliance. This repository is independent from the legacy `pattanisport` system.

This public repository is for source control, specifications, issues, pull requests, review, and contributor collaboration. It is not a production runtime, a production database, or a business-process engine. Never add real member, athlete, staff, club, welfare, finance, or credential data.

## Current status

The project is establishing its technical baseline and proposed M0.2 technology/runtime decisions. Membership, QR registration, training, competition, finance, welfare, and evidence-readiness features are not implemented. A scoring/assessment engine is outside the product scope, not a planned later phase.

Start with:

- [Architecture](docs/architecture.md)
- [Assessment-ready management scope](docs/assessment-readiness.md)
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
- Raw operational facts are preserved separately from readiness findings and derived management reports.
- Historical records use explicit effective dates; released evidence packages preserve source revisions and disclosure history.
- Organization scope and field permissions are enforced server-side.
- Public projections are deliberately smaller than internal records.
- Criteria references map to ordinary work and evidence; evidence completeness never constitutes an assessment verdict.
- Reports and evidence packages are traceable to their source facts, requirement versions, period and authorized scope.

## Independent Review and Audit

The project welcomes independent review from:

- software architects;
- database engineers;
- security and privacy reviewers;
- data scientists and QA engineers;
- accessibility specialists;
- sports-management specialists; and
- people familiar with association operations and assessment evidence requirements.

You do not need to implement code to contribute. Reviews of specifications, tests, data models, threat assumptions, evidence requirements, and documented findings are valuable contributions.

Use the central [Audit Matrix](AUDIT.md), follow the [audit process](docs/audit-process.md), and consult the [reviewer guide](docs/reviewer-guide.md). Open or join an [`audit` issue](https://github.com/kuyeee/pattani-sport-mis/issues?q=is%3Aissue+label%3Aaudit) for a bounded review. Security findings that could enable an attack must not be posted publicly; follow [SECURITY.md](SECURITY.md).

## Contributing safely

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) before proposing changes. Only synthetic fixtures may be committed. Do not commit secrets, `.env` files, database dumps, backups, production configuration, or personally identifiable information.

## License

No open-source license has been selected yet. Until maintainers add one, copyright law reserves reuse rights. Contributions are accepted for review under the repository governance process; contributors should raise licensing questions before substantial code contributions.

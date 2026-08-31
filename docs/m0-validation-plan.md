# M0 Non-feature Validation Plan

- **Status:** Proposed plan, not executed
- **Review date:** 2026-08-31
- **Related issues:** #12, #13, #17, #18, #19, #20
- **Execution authority:** Requires a reviewed spike plan and separate authorization; this change contains no scaffold, migration, or domain implementation

## Purpose and comparison protocol

Distinguish a reasoned technology recommendation from measured evidence. The proposed Laravel/PHP/PostgreSQL baseline must pass the same capability checks used for alternatives; a documentation preference cannot be reported as a benchmark winner.

Before execution, reviewers approve exact tool versions, disposable environment identity, synthetic fixture manifest, resource limits, timing methodology, pass criteria, and teardown targets. Record host and maintainer proficiency separately from upstream capabilities. Use identical generic records, request patterns, hardware quotas, and failure injection across comparisons. Report unsupported cases and additional components rather than quietly changing the workload.

The application comparison targets are Laravel 13/PHP 8.5, NestJS 12/Node.js 24 LTS, and Django 5.2 LTS/Python 3.13. Database comparison targets are PostgreSQL 18 and a pinned supported MySQL or MariaDB line that the actual host can provide; the latter cannot be chosen until its inventory exists. Do not treat MySQL and MariaDB as one interchangeable engine. Migration-tool comparison follows the chosen stack's native migrator or explicit ORM tool.

## Bounded technical fixtures

Use temporary generic probe records, not Person, Membership, Competition, Finance, Welfare, QR, or SAT schemas. A probe may have an opaque identifier, synthetic scope label, revision counter, bounded interval, and a small versioned metadata object. A synthetic principal is a stub, not a real account or provider integration.

Synthetic Club Amber and Synthetic Club Violet identify scope labels only. No real names, contact details, government identifiers, production exports, actual criteria, official results, or private endpoints enter the exercise. Readiness probes use deliberately generic requirements and must not calculate assessment scores or imply criterion compliance. Fixtures are deterministic and discarded in an isolated environment after evidence is collected.

## Representative non-feature test matrix

| Probe | Boundary/risk represented | Required evidence | Current result |
| --- | --- | --- | --- |
| Clean locked setup twice | Contributor setup, runtime parity | Version/image/lock identities; setup time; identical test result without manual repair | Not run |
| Generic module import violation | All module boundaries | Forbidden dependency is detected; declared contract import passes | Not run |
| Unique/FK/check/range conflict | Registry-style integrity without registry implementation | Valid writes pass; invalid/replayed writes fail atomically; exact engine/version recorded | Not run |
| Concurrent revision updates | High-risk command consistency | Two competing updates yield one correct outcome or bounded retriable conflict; no lost update | Not run |
| Scoped generic query and metadata | Canonical vs projection ownership | Scoped results, JSON/index/view/window behavior and representative query plans; no copied source of truth | Not run |
| Clean/prior-state schema probe | Migration correctness | Ordered state, content manifest, transaction outcome, preserved counts, constraint/grant verification | Not run |
| Failed/cancelled/competing migration probe | Deployment locks and recovery | Exactly one executor, timeout/cancellation behavior, no false success on skipped migration, truthful recovery | Not run |
| Scoped principal/policy stub | Identity and all protected module boundaries | Amber/Violet role/object/field/state/purpose/time allow/deny matrix; stale grant and batch substitution failures | Not run |
| Audited generic privileged command | Audit and high-risk transition contract | Success/denial/failure evidence, correlation, tamper resistance, no secret logging | Not run |
| Supervised synthetic no-op work | Infrastructure queue, not domain Work Queue | Restart, retry limit, idempotency, failed-work visibility and shutdown behavior | Not run |
| Generic accessible form | Responsive staff interaction feasibility | Keyboard/error/focus/zoom/screen-reader checks; task time and touch count; no feature workflow | Not run |
| Backup/restore and provider exit | Recovery/portability | Encrypted synthetic backup restored in a second isolated target; counts/checksums, measured recovery point/time | Not run |
| Dependency/container audit | Supply chain | Lockfile and image provenance, advisories, timestamp, disposition; unavailable audit is not a pass | Not run |

Each row maps to [test-architecture.md](test-architecture.md). Generic probes establish testing mechanics only; they cannot satisfy future domain-specific permission, migration, official-result, readiness-report, or package-integrity tests.

## Provider design evidence (no provider implementation)

For Issue #19, compare first-party credential operation and institutional OIDC against hosting support, identity authority, MFA/step-up, account lifecycle, recovery staffing, outage behavior, deprovisioning latency, privacy, accessibility, cost/ownership, and exit. Independent security reviewers approve assurance mapping and residual risks before any provider is selected. Stubs must never be presented as evidence that a real authentication provider is safe.

## Evidence record and decision gates

For each probe record: exact revision, versions, environment/resource limits, command or procedure, synthetic fixture identity, expected result, observed result, timing, skip/failure reason, operator, reviewer, and artifact location. Public evidence contains summaries and safe manifests, not secret values, production topology, database dumps, or raw account/session data.

An owner must be named for application maintenance, database/recovery, runtime operations, identity/security, contributor setup, and test maintenance before ADR acceptance. A maintainer also agrees the onboarding target time and recovery objectives before measuring them. Unknown owners/objectives remain blank gates, not assumptions.

Unmet evidence keeps the relevant issue open. No test result is inferred from a framework feature list or a passing repository-documentation test. No independent review is claimed by the author executing this plan.

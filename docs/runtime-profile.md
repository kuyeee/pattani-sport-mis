# Runtime and Deployment Profile

- **Status:** Proposed and unverified
- **Owner:** Must be assigned before ADR acceptance
- **Provider:** Not yet supplied
- **Purpose:** Provider-neutral minimum contract for the M0.2 stack

## Supported runtime matrix

| Layer | Proposed line | Role | Update rule |
| --- | --- | --- | --- |
| Linux | Provider-supported 64-bit distribution | OCI host and process runtime | Apply security maintenance within the approved provider lifecycle |
| PHP | 8.5.x | Application web/CLI runtime | Latest compatible security-supported patch after staging verification |
| Laravel | 13.x | Application framework | Latest compatible patch resolved by Composer |
| Composer | 2.x | PHP dependency installation and canonical scripts | Pinned bootstrap version; install from committed lockfile |
| PostgreSQL | 18.x | Canonical transactional database | Latest supported minor after restore and compatibility verification |
| Node.js | 24 LTS | Asset and browser-test tooling only | Latest compatible LTS patch after lockfile verification |
| npm | Version shipped/pinned for Node 24 toolchain | Development dependency installation | Use committed lockfile; never needed by the running PHP web process |

The exact image digest, Linux distribution, extensions, Composer version, Node patch, and npm patch are implementation-time decisions recorded in the future bootstrap and deployment inventory. This document does not create that scaffold.

## Process model

One immutable application artifact supplies distinct supervised roles:

| Role | Minimum responsibility | Prohibited behavior |
| --- | --- | --- |
| Reverse proxy/TLS endpoint | HTTPS termination, request limits, trusted proxy headers, health routing | Application authorization or public database exposure |
| Web | PHP-FPM request handling; server-owned validation and commands | Schema migration on startup or unsupervised background loops |
| Worker | Approved asynchronous jobs with bounded retry, idempotency, correlation, and failure visibility | Using GitHub Actions as the worker or activating unapproved business jobs |
| Scheduler | Triggers explicitly approved application schedules under supervision | Running on developer laptops or GitHub as the production scheduler |
| Migration job | Runs reviewed migrations once under a dedicated identity and deployment lock | Sharing broad database rights with the web identity |

If no approved asynchronous workflow exists, the worker role may remain absent. The first queue may use PostgreSQL through Laravel's database queue to avoid an unjustified service, but only after idempotency, retry, failure, and capacity evidence is reviewed. Redis or a broker requires its own need and operational owner.

## Storage and network boundaries

- PostgreSQL uses private networking, encrypted transport when not on a protected local socket, and separate application/migration/reporting/backup identities.
- The application artifact and configuration are immutable across process roles. Secrets are injected at runtime and excluded from images, source, logs, and build output.
- Uploaded files are not authorized in M0.2. Any future file store needs classification, malware/content controls, retention, backup, access, and deletion rules.
- Local ephemeral files and caches are disposable. A deployment cannot depend on one web instance's writable filesystem.
- Outbound network access is deny-by-default or allowlisted where the platform permits it. No external messaging is enabled by the baseline.

## TLS and HTTP contract

- Redirect HTTP to HTTPS at the trusted edge and use a current secure TLS policy.
- Configure Laravel trusted proxies/hosts explicitly; never trust arbitrary forwarded headers.
- Use secure, HTTP-only, same-site session cookies; apply CSRF protection to state-changing browser requests.
- Set content, framing, referrer, and transport security headers through a reviewed edge/application policy.
- Health endpoints disclose no secrets, versions, personal data, or privileged state.

## Deployment sequence contract

1. Build once from reviewed source and committed lockfiles; record source revision, dependency state, image digest, and security-scan result.
2. Verify runtime versions, configuration schema, secrets presence, database compatibility, and backup/restore gate without printing sensitive values.
3. Put compatible additive application/database changes in place according to the expand-contract plan.
4. Acquire the deployment migration lock and run the reviewed migration with the dedicated identity.
5. Run synthetic-safe health checks and release the web role gradually or atomically according to the provider capability.
6. Start/restart separately supervised workers only after schema compatibility is confirmed.
7. Observe errors, authorization denials, queue state, database capacity, and integrity checks; execute documented forward recovery if a gate fails.
8. Record who deployed, what artifact/schema revision ran, the outcome, and linked approval without including secrets or operational PII.

Production web startup must never mutate the schema. A rollback of application artifacts does not imply a database rollback; compatibility and forward recovery govern the deployment.

## Required hosting inventory

Before ADR acceptance, attach evidence for:

- provider/service, region, account ownership, OS/architecture, OCI support, resource quotas, maintenance windows, and exit/export path;
- PHP 8.5 extensions, FPM, CLI parity, process supervision, scheduler precision, worker lifetime, termination grace, and restart behavior;
- reverse proxy, DNS, certificate ownership/renewal, TLS policy, request/body/time limits, and trusted-proxy topology;
- PostgreSQL product/version, extensions, connection limits/pooling, TLS verification, storage/IOPS, maintenance, monitoring, replication, backup, retention, restore, and point-in-time recovery;
- secret injection/rotation, log/metric destinations and retention, alert ownership, clock synchronization, and incident contacts;
- artifact registry, signing or provenance, vulnerability scanning, deployment permissions, rollback/forward-recovery mechanics, staging parity, and change audit; and
- approved recovery point, recovery time, availability, capacity, retention, privacy, and data-residency objectives.

## Portability and exit

The application uses standard OCI, PHP, PostgreSQL, HTTPS, and file/export interfaces. Provider adapters remain at infrastructure boundaries. Before selecting a provider, demonstrate export of source-independent PostgreSQL backups, configuration inventory, secret rotation, artifact retrieval, and restore into a second compatible environment using synthetic data.

## Current verification status

No provider inventory or runtime spike is attached. The current contributor workstation cannot run the proposed PHP/PostgreSQL/container path with its presently installed tools. Therefore every runtime, deployment, worker, migration, backup, restore, and portability item in this document remains a review gate rather than verified evidence.

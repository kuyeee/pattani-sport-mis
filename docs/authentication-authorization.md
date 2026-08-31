# Authentication and Authorization Contract

- **Status:** Proposed; no authentication or authorization code is included
- **Canonical owner:** Identity owns accounts, credential/authenticator references, sessions, role definitions/grants, and authorization policy versions
- **External references:** Registry owns Person and Organization; Governance owns appointments; operational relationship owners retain affiliations/membership facts

Ownership follows [module-boundaries.md](module-boundaries.md) and [canonical-core.md](canonical-core.md). This document introduces no new Access Control or Organization module and transfers no canonical facts between contexts. Audit owns append-oriented decision evidence; an authentication provider owns its credential material if that provider is later selected.

## Identity boundary

An `Account` is a login principal, not a person record. It has an opaque stable identifier, lifecycle state, login identifiers, credential/authenticator references, and security events. An account may be deliberately linked to one canonical `Person` after an attributable identity-resolution action, but neither email nor display name is proof of that link.

Self-registration is disabled. Account invitation, activation, suspension, recovery, link/unlink, and closure are high-risk commands. They preserve history and cannot delete the person's operational record. Machine/service identities, if later needed, use a separate account type and credential policy; a human account is not reused by a worker.

Either an approved OIDC provider or a reviewed first-party mechanism may authenticate an account through the adapter. For OIDC, a stable issuer-plus-subject pair maps to the account; provider claims do not directly create roles, organization scope, or canonical person attributes unless a separately governed synchronization contract says so. Neither mechanism has been selected.

## Provider and assurance decision gate

| Option | Potential fit | Required evidence before selection |
| --- | --- | --- |
| First-party Laravel authentication with Fortify-style flows | Standalone users without an institutional identity provider | Hosting crypto/session support; maintained MFA implementation; credential/recovery operators; verified notification channels; breach response and patch ownership |
| Approved OIDC provider | Institution-governed workforce identity and centralized lifecycle | Issuer/tenant ownership; provisioning/deprovisioning authority; issuer/subject binding; validated assurance claims; MFA/step-up and logout/revocation semantics; recovery, privacy, residency, availability, and exit contract |

No credential provider is selected without the hosting and identity requirements required by Issue #19. Ordinary low-risk access targets single-factor authentication with the safeguards below; privileged access and high-risk commands target two-factor authentication with a phishing-resistant option. Identity proofing and canonical Person linking remain separate decisions. Any chosen provider must demonstrate equivalent assurance or deny the affected capability.

For an OIDC candidate, require authorization-code flow with PKCE, exact redirect allowlists, state/nonce, issuer/audience/signature/expiry validation, and a reviewed claim-to-assurance mapping. Provider session/MFA claims never replace application authorization. Deprovisioning/revocation must terminate or promptly invalidate MIS sessions under a reviewed latency bound; a provider outage cannot grant access or weaken step-up.

## Authentication baseline

### Passwords (requirements if first-party credentials are selected)

- Hash with PHP/Laravel Argon2id using reviewed parameters that are benchmarked on the approved runtime and rehashed when policy increases.
- Accept at least 64 characters and Unicode; require at least 15 characters for the first-party baseline. Do not impose composition rules or silently truncate.
- Reject common, expected, compromised, and context-specific values through a locally enforceable blocklist that does not disclose a candidate password to a third party.
- Do not force periodic changes. Require reset for suspected compromise, exposed credential evidence, or an attributable recovery event.
- Rate-limit by account and risk-aware request context without making account enumeration easier. Generic responses protect login and recovery identifiers.
- Never log, audit, or export passwords, recovery secrets, one-time codes, or authenticator secrets. Persist passwords/recovery codes only as verifiers. If local TOTP is approved, encrypt its verification seed with a runtime-managed key and restrict decrypt access; a hash alone cannot verify TOTP. WebAuthn stores the required public credential metadata, not a user's private key or biometric template.

### Multi-factor authentication (regardless of provider)

- Activating Association System Administrator, Identity Steward, Security Administrator, or break-glass privilege requires MFA.
- Offer a phishing-resistant WebAuthn/passkey authenticator for the AAL2-inspired privileged path. The implementation must verify origin, relying-party identity, user verification, challenge freshness, sign count/clone signals where supported, and attestation policy without unnecessary device tracking.
- TOTP may be an explicitly approved transitional/accessibility fallback. Enrollment and replacement require a fresh, appropriately assured reauthentication and confirmation with the new factor; a provider ceremony must prove equivalent assurance. TOTP alone must not be described as phishing-resistant.
- MFA reset is a high-risk recovery command requiring independent verification, reason, notification through an already verified channel, session revocation, and audit review. A help-desk actor cannot approve their own reset.
- One-time recovery codes are high entropy, stored only as verifiers, displayed once, individually revocable/consumable, and regenerated as a set after use or suspected exposure.

This design uses NIST SP 800-63B-4 as risk guidance but does not claim formal AAL certification until the complete verifier, authenticator, lifecycle, and operational controls are independently assessed.

## Session policy

The following timeout values are proposed project risk limits, not claims of upstream defaults or independently verified assurance compliance. Security and staff-usability review must approve them.

- Use opaque server-side session identifiers in `Secure`, `HttpOnly`, `SameSite=Lax` cookies with a narrow host/path scope; state-changing requests require CSRF protection. PostgreSQL-backed session state is the proposed shared store; instance-local file sessions cannot satisfy multi-instance revocation.
- Rotate the session identifier after login, MFA completion, recovery, and any privilege/scope change. Revoke existing sessions after password or MFA reset, account suspension, and material role change.
- Standard interactive sessions have a 30-minute inactivity limit and 12-hour absolute limit. Privileged sessions have a 15-minute inactivity limit and 8-hour absolute limit.
- High-risk commands require a fresh MFA-backed authentication no older than 15 minutes and cannot rely only on possession of an old session.
- “Remember me” is disabled for privileged access. Concurrent sessions are visible to the account holder and administrators with permission; either can revoke them under audited policy.
- Session records and logs minimize network/device data, document retention, and never expose the raw session identifier.

## Authorization model

Every application operation evaluates a policy over:

```text
actor account + effective role grant + organization scope + action
+ target object/owner + field set + record state + declared purpose + time
```

All dimensions are allowlisted. A missing rule, unknown state, expired grant, stale session, cross-organization target, or unavailable policy dependency denies the operation. List, search, count, nested relation, export, attachment, batch, job, and projection access apply the same object/field scope; filtering only after retrieval is insufficient.

### Role grants

A role grant is an explicit Identity-owned record with account, role, organization scope, allowed purpose where applicable, effective start/end, granting actor, reason/approval reference, and revocation history. It never derives automatically from a mutable job title, affiliation, or governance appointment. Role names below are proposed capabilities, not a reassignment of canonical data ownership.

Initial role vocabulary for policy design is:

- **Association System Administrator:** runtime/account administration; no implicit right to alter official facts, released evidence packages, finance, or welfare records;
- **Security Administrator:** authenticator, session, grant, and security-response duties, separated from operational approval where practicable;
- **Identity Steward:** controlled person/account link and identity-resolution commands;
- **Association Operator/Reviewer:** explicitly assigned operational commands and review scopes;
- **Club Administrator/Operator:** commands only for the granted club and allowed fields/states; and
- **Independent Auditor:** read-only approved projections/evidence, with sensitive fields minimized and no privilege mutation.

Role names do not grant capabilities by convention. The reviewed policy matrix is the authority.

### Governance appointments

A Governance-owned appointment describes a real-world governance relationship with effective dates and evidence. It may trigger a request for an application role, but a separate authorized actor must approve and create the Identity-owned role grant. Affiliation likewise supplies operational evidence, not permission. If a grant is conditional on an appointment/affiliation, policy must deny when that prerequisite expires or is revoked, while Identity records the consequent review/revocation without changing the source fact or deleting history.

### Field, state, and purpose controls

- Sensitive identity/contact, welfare, finance, credential, and security fields need explicit read/write rules; object access does not imply field access.
- Closed, verified, superseded, or immutable records expose different commands from drafts. State transitions are domain commands, not arbitrary field updates.
- Export, support, audit, assessment-evidence preparation, and incident-response purposes are distinct when they imply different data access. Purpose is selected from an approved set and audited; free text cannot expand privilege.
- Derived or public projections have their own access contract and never inherit internal canonical-field access by accident.

## Synthetic two-club permission matrix

The labels below are deliberately synthetic and identify no real organization or person.

| Actor | Synthetic Club Amber record | Synthetic Club Violet record | Association-wide sensitive fields | Role grants | Expected result |
| --- | --- | --- | --- | --- | --- |
| Amber Club Operator scoped to Amber | Allowed commands/fields in allowed states | Any direct/list/search/export access | Denied | Denied | Amber allowed narrowly; Violet denied without existence leak |
| Violet Club Administrator scoped to Violet | Any direct/list/search/export access | Approved club-admin commands/fields | Denied | Denied | Violet allowed narrowly; Amber denied without existence leak |
| Association Operator with both scopes | Explicit operational commands in both | Explicit operational commands in both | Only individually allowlisted fields | Denied | Scope alone does not unlock sensitive fields or grants |
| Identity Steward | Identity-resolution fields needed for approved command | Same | Only identity fields needed for purpose | Denied | No unrelated club operations or bulk export |
| Security Administrator | No operational mutation by default | No operational mutation by default | Account/security metadata only | Grant commands requiring separation/approval | No implicit domain-data access |
| Independent Auditor | Approved read-only evidence projection | Approved read-only evidence projection | Minimized/approved only | Denied | No writes; export separately authorized and audited |

Required tests substitute identifiers, request nested objects, enumerate lists/counts, alter organization parameters, request disallowed fields, submit batch targets from both clubs, retry stale sessions, and invoke background jobs. Denials must not reveal whether an out-of-scope object exists.

## Privilege administration and break-glass

- No account can approve or grant its own privilege, MFA reset, or exception.
- Privileged grants are time-bounded where the duty is temporary and reviewed periodically against appointments and current responsibility.
- A break-glass account is disabled or unusable for routine work, independently controlled, MFA-protected, time-limited on activation, restricted to the stated incident purpose, and monitored in real time.
- Break-glass use requires incident/reason reference, records commands and outcomes, notifies an independent reviewer, revokes the exceptional session after the window, and receives mandatory post-use review.
- Application administrators cannot alter or erase their own grant/audit evidence through normal application permissions.

## Audit requirements

Record safe metadata for login success/failure, factor enrollment/removal/reset, recovery request/completion, session creation/revocation, account lifecycle, account/person link change, grant request/approval/revocation/expiry, authorization denial where risk policy requires it, and break-glass activity.

Events include actor, target stable identifier, organization scope, command, decision/outcome, effective/recorded time, correlation identifier, reason/approval reference where applicable, and safe before/after revision. Exclude passwords, raw tokens/codes, session identifiers, biometric/authenticator secrets, and unnecessary PII.

## Required tests and unresolved gates

Before implementation acceptance, test login enumeration resistance, rate limiting, password rules, Argon2id rehash, CSRF, session fixation/rotation/revocation/expiry, MFA challenge/replay/recovery, stale roles, self-grant, field/state/purpose denials, two-club isolation across every access shape, break-glass expiry, and immutable audit evidence.

Still unresolved are the provider/identity/hosting inventory and selection, maintained WebAuthn library/integration, verified recovery channels and staffed ceremony, device/shared-workstation constraints, notification ownership, support hours, retention approval, and accessibility/usability results. These are acceptance gates, not implementation assumptions.

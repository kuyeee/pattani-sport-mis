# ADR-0007: Provider-neutral session authentication and contextual authorization

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Define a trusted authentication adapter and server-side session boundary; defer credential-provider selection; adopt deny-by-default role and contextual policy checks
- **Required review:** Independent identity, authorization, security, privacy, and audit review

## Context

No institutional identity provider, federation contract, user lifecycle authority, recovery operation, or hosting identity capability has been supplied. Selecting a credential provider without that evidence is expressly outside Issue #19. The MIS still needs a concrete session and authorization boundary that cannot confuse a person's governance appointment with application privilege.

## Decision

Laravel's authentication/session contracts form the application boundary. The authentication adapter produces a locally governed `Account` principal from a verified provider assertion or first-party ceremony; it never directly creates roles or canonical person facts. Use same-origin server-side sessions in secure cookies rather than browser bearer tokens.

Two provider paths remain under review:

- a first-party Laravel/Fortify-style account and Argon2id password flow, plus a separately reviewed WebAuthn implementation; or
- an approved OIDC provider using stable issuer/subject identifiers and documented assurance, provisioning, deprovisioning, recovery, availability, privacy, and exit behavior.

Neither is selected until the identity and hosting inventory is reviewed. Self-registration, social login, and long-lived application API tokens are excluded from the baseline.

Regardless of provider, privileged role activation requires multi-factor authentication. The target phishing-resistant method is WebAuthn/passkey; TOTP may be a controlled transitional fallback but does not support a claim of phishing resistance.

Authorization combines effective-dated role grants with organization, object, ownership, field, record-state, and purpose checks. Policies deny by default and execute on every command and query. A governance appointment may be evidence considered by an approved grant workflow, but is never itself an application permission.

The complete contract, provider gate, assurance targets, and synthetic two-club matrix are in [authentication-authorization.md](../authentication-authorization.md).

## Alternatives considered

- Selecting first-party credentials now was rejected because recovery staffing, notification channels, device constraints, and credential-operation ownership are unknown.
- Selecting an external OIDC provider now was rejected because no approved provider, tenant, assurance, lifecycle, recovery, privacy, or availability contract exists.
- Passwordless-only authentication was deferred until device recovery, shared-device, accessibility, and maintainer support are tested.
- Pure RBAC was rejected because roles alone cannot enforce organization, object, field, purpose, and record-state boundaries.
- Encoding application roles in governance appointments was rejected because it creates privilege from operational data and undermines explicit grant/revocation/audit controls.

## Consequences

Provider selection remains an explicit gate, while application policies and tests can target a stable principal/session contract. Credential lifecycle, MFA enrollment/recovery, session revocation, role grants, exceptional access, and authorization denials require auditable commands and regression tests. Account/person linking is deliberate and attributable; email or display name is never identity proof.

## References

- [Laravel 13 authentication](https://laravel.com/framework/docs/13.x/authentication)
- [Laravel 13 authorization](https://laravel.com/framework/docs/13.x/authorization)
- [Laravel 13 hashing](https://laravel.com/framework/docs/13.x/hashing)
- [Laravel 13 sessions](https://laravel.com/framework/docs/13.x/session)
- [Laravel Fortify](https://laravel.com/framework/docs/13.x/fortify)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## Acceptance and revisit

Acceptance requires the provider/identity/hosting inventory, assurance mapping, threat review, maintained WebAuthn implementation selection, recovery ceremony approval, two-club permission tests, session/MFA security tests, accessibility/usability evidence, and an explicit independent-review decision. Revisit when identity authority, provider, or assurance requirements change.

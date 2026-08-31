# Contributing

Pattani Sport MIS welcomes code, documentation, tests, research, and independent review. All contributions must respect the greenfield boundary and public-repository privacy rules.

## Before contributing

1. Read `README.md`, `AGENTS.md`, `GOVERNANCE.md`, and the relevant architecture and policy documents.
2. Search existing issues and pull requests.
3. Open a scoped issue before substantial work or any change to a canonical contract.
4. Use only synthetic data and run the repository safety checks.
5. Keep one pull request focused on one reviewable outcome.

Do not include real names, email addresses, phone numbers, national identifiers, member or athlete datasets, production configuration, credentials, backups, or database dumps.

## Pull requests

Explain the problem, scope, architecture/data/security/privacy effects, tests, limitations, and review needs. Link the governing issue. A maintainer may request an architecture decision record for a durable or cross-cutting choice.

Authors must not merge critical security or data-integrity changes without independent review except for documented emergency remediation followed by post-merge review.

## Independent Reviewer Workflow

An independent reviewer does not need to write code. Useful review areas include:

- architecture and database design;
- security and privacy;
- data-quality controls and lineage;
- accessibility and staff workload;
- testing strategy;
- criteria-to-evidence mapping and report verification; and
- documentation accuracy and internal consistency.

Use this workflow:

`Issue → Review scope → Findings → Finding severity → Proposed remediation → PR or remediation issue → Re-review → Close`

1. **Issue:** open an audit-review issue or join an existing scoped audit.
2. **Review scope:** agree on files, evidence, questions, exclusions, and expected output.
3. **Findings:** record reproducible observations with references; never disclose an exploitable vulnerability publicly.
4. **Finding severity:** classify each finding using the scale below.
5. **Proposed remediation:** describe the desired property and verification method without forcing one implementation.
6. **PR or remediation issue:** link the corrective change or a bounded follow-up task.
7. **Re-review:** verify the correction and regression evidence.
8. **Close:** close only after verification, documenting accepted residual risk where relevant.

### Finding severity

| Severity | Meaning |
| --- | --- |
| Critical | Enables severe security, privacy, official-record, or evidence-integrity harm; blocks release or the affected evidence package. |
| High | Likely material harm or loss of a required control; remediation is required before the affected capability is relied upon. |
| Medium | Meaningful weakness with limited likelihood, scope, or workaround. |
| Low | Minor robustness, clarity, or maintainability weakness. |
| Informational | Observation or improvement opportunity without a demonstrated defect. |

Security findings containing attack-enabling details must follow `SECURITY.md`, not the public audit-finding template.

## Review conduct

Review the work, not the person. State evidence, distinguish facts from assumptions, disclose conflicts of interest, and give authors a reasonable opportunity to respond. Maintainers retain final repository decisions and must document material disagreements.

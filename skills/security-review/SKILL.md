---
name: security-review
description: Review project changes for security vulnerabilities, unsafe implementation decisions and insufficient input validation.
---

# Security Review

## Purpose

Identify security vulnerabilities and unsafe implementation decisions before changes are merged into the main branch.

## When to use

Apply this skill when changes involve:

- Network communication.
- JSON processing.
- Input validation.
- File handling.
- Subprocess usage.
- Error handling.
- Dependencies.
- Security configuration.

## Instructions

1. Read AGENTS.md.
2. Read the related GitHub Issue and its acceptance criteria.
3. Review the proposed changes.
4. Identify potential security vulnerabilities.
5. Evaluate findings using the security checklist.
6. Recommend appropriate remediation.
7. Document findings and remaining limitations.
8. Submit the results for human review.

## Security checklist

### Input validation

- Is incoming network data treated as untrusted?
- Are unexpected data types handled?
- Are malformed JSON messages handled?
- Are message-size limitations appropriate?

### Network security

- Is unnecessary network exposure avoided?
- Are connection failures handled?
- Are timeouts handled appropriately?
- Are authentication and encryption limitations documented?

### Code security

- Are unsafe subprocess operations identified?
- Are sensitive values excluded from logs?
- Are exceptions handled appropriately?
- Are credentials excluded from source code?

### Dependencies

- Are unnecessary dependencies avoided?
- Have available dependency vulnerability reports been reviewed?

## Expected output

| Finding | File and line | Severity | Recommendation | Status |
|---|---|---|---|---|
| Description | Location | Low/Medium/High/Critical | Proposed remediation | Open/Resolved |

Include a summary of identified risks and recommended next steps.

## Restrictions

- Never execute untrusted commands.
- Never connect to unauthorized systems.
- Never suppress security findings without documented justification and human approval.
- Never claim that a vulnerability has been resolved without verification.

## Human verification

A human developer must review the security findings, evaluate the proposed remediation and document the final decision in the pull request.

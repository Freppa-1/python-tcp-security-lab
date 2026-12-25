---
name: pr-verification
description: Verify pull requests against acceptance criteria, test results, security findings and project requirements.
---

# Pull Request Verification

## Purpose

Ensure that proposed changes are tested, documented and reviewed before being merged into the main branch.

## When to use

Apply this skill before submitting, reviewing or approving a pull request.

## Instructions

1. Read AGENTS.md.
2. Read the associated GitHub Issue.
3. Identify the acceptance criteria.
4. Review the Git diff.
5. Verify that the changes remain within the scope of the Issue.
6. Identify relevant test cases.
7. Review actual test results.
8. Review available GitHub Actions results.
9. Identify incomplete requirements and potential regressions.
10. Produce a verification report for human review.

## Verification checklist

### Scope

- Does the PR address the related Issue?
- Are unrelated changes excluded?
- Are technical decisions documented?

### Testing

- Have relevant acceptance criteria been tested?
- Have valid and invalid inputs been considered?
- Has error handling been verified?
- Have potential regressions been evaluated?

### Security

- Has the security-review skill been applied where relevant?
- Have available security checks been reviewed?
- Have unresolved security findings been documented?

### Documentation

- Has relevant documentation been updated?
- Has AI usage been disclosed?
- Have applied Agent Skills been documented?
- Has human verification been documented?

## Expected output

| Acceptance criterion | Verification method | Actual result | Status |
|---|---|---|---|
| Criterion | Test or manual review | Observed result | Pass/Fail/Not tested |

The verification report must also include:

- Tests performed.
- Failed or incomplete tests.
- Identified regressions.
- Remaining limitations.
- Recommended next steps.

## Restrictions

- Never fabricate test results.
- Never mark an unperformed test as passed.
- Never ignore failed security checks.
- Never approve changes automatically.

## Human verification

The human developer must review the verification report and determine whether the pull request is ready to be merged.

The final approval and merge decision must always be made by a human.

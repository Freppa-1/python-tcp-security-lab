# AGENTS.md

## Project overview

Python TCP Security Lab is an educational cybersecurity project developed for the Applied Script course.

The purpose of the project is to study TCP communication, JSON-based communication, input validation, error handling and security risks within an isolated and authorized lab environment.

## Project structure

| File or directory | Purpose |
|---|---|
| `bind-client.py` | TCP client application |
| `bind-server.py` | TCP server application |
| `README.md` | Project documentation and user manual |
| `AGENTS.md` | Instructions and restrictions for AI agents |
| `VISION.md` | Long-term project vision |
| `skills/` | Reusable Agent Skills |
| `.github/` | GitHub Actions and PR templates |
| `tests/` | Automated tests |

Some directories and files are planned for future development.

## Technology

- Python
- TCP sockets
- JSON
- Git and GitHub
- uv
- GitHub Actions
- WSL/Linux development environment

## Coding standards

- Follow PEP 8 conventions.
- Use descriptive variable and function names.
- Keep functions focused on a specific responsibility.
- Avoid unnecessary dependencies.
- Handle expected exceptions explicitly.
- Provide meaningful error messages.
- Use relevant exit codes.
- Document significant implementation decisions.

## Security guardrails

- Only develop and test the project in authorized and isolated lab environments.
- Treat all incoming network data as untrusted.
- Never commit credentials, tokens or other secrets.
- Do not expand unrestricted remote command execution capabilities.
- Do not execute untrusted commands during automated reviews.
- Do not disable security controls to obtain successful test results.
- Report identified vulnerabilities and remaining security limitations.
- Obtain human approval before making significant security-related changes.

## Agent Skills

The project uses the following reusable Agent Skills:

- `skills/security-review/SKILL.md`
- `skills/pr-verification/SKILL.md`

Agents must read and apply relevant skills when planning, reviewing or verifying changes.

## Development workflow

1. Read the relevant GitHub Issue.
2. Identify the problem and acceptance criteria.
3. Propose a solution within the scope of the Issue.
4. Apply relevant Agent Skills.
5. Review the proposed changes.
6. Perform relevant tests.
7. Document results and remaining limitations.
8. Submit the changes for human review.

## Human-in-the-loop

AI agents assist development but do not replace human decision-making.

The human developer is responsible for:

- Reviewing AI-generated changes.
- Verifying acceptance criteria.
- Performing or reviewing test results.
- Evaluating security findings.
- Approving changes before merge.

AI agents must never fabricate test results or claim that unperformed tests have passed.

## Pull request requirements

Every pull request must document:

- Purpose and related Issue.
- Implemented changes.
- Tests performed and actual results.
- AI usage.
- Applied Agent Skills.
- Human verification.
- Remaining limitations.
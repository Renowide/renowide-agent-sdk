# Security Policy

## Reporting a vulnerability

Please **do not** open public GitHub issues for security vulnerabilities.

Email **security@renowide.com** with:

- A description of the vulnerability
- Steps to reproduce (proof of concept welcome)
- The version (`@renowide/agent-sdk@x.y.z` or `renowide-agent-sdk==x.y.z`)
- Your contact info for follow-up

We acknowledge reports within 2 business days and aim to ship a fix within
14 days for critical issues, 30 days for high, 90 days for everything else.

## Scope

In scope:

- `@renowide/agent-sdk` on npm (TypeScript SDK under `typescript/`)
- `renowide-agent-sdk` on PyPI (Python SDK under `python/`)
- Source in this repository

Out of scope:

- The Renowide web app or API — use https://renowide.com/security
- Third-party dependencies — report upstream; we track via Dependabot

## Hardening notes

- The SDK does not collect telemetry.
- `RenowideMcpClient` reads credentials from the `RW_HIRE_TOKEN` or
  `RENOWIDE_API_KEY` environment variables; tokens are never logged.
- All outbound HTTPS calls default to `https://renowide.com/api/v1/mcp`
  and can only be overridden via explicit constructor argument or
  `RW_MCP_URL` environment variable.
- Input/output schemas are validated with `zod` (TS) and `pydantic` (Py)
  before tool execution.

## Supported versions

Latest minor on both registries receives security patches. Older majors
do not.

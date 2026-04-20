# renowide-agent-sdk — moved

This repository has been consolidated into the main Renowide developer
tooling monorepo:

> **👉 [github.com/Renowide/renowide-cli](https://github.com/Renowide/renowide-cli)**

All development — issues, PRs, releases — now happens there.

## Where things live now

| What you had here | Where it lives in `renowide-cli` |
|---|---|
| `typescript/` (npm `@renowide/agent-sdk`) | [`packages/agent-sdk/`](https://github.com/Renowide/renowide-cli/tree/main/packages/agent-sdk) |
| `python/` (PyPI `renowide-agent-sdk`) | [`python/renowide-agent-sdk/`](https://github.com/Renowide/renowide-cli/tree/main/python/renowide-agent-sdk) |
| `schemas/renowide.schema.json` | [`schemas/renowide.schema.json`](https://github.com/Renowide/renowide-cli/tree/main/schemas/renowide.schema.json) |

## Installation (unchanged)

```bash
npm install @renowide/agent-sdk   # >= 0.4.0 ships from the new repo
pip install renowide-agent-sdk    # >= 0.4.0 ships from the new repo
```

The npm package name, PyPI package name, and public API are unchanged.

## What's new in 0.4.0

- Ships alongside **Canvas Kit v2** (Path C — SDUI + `custom_embed`)
  via the companion packages `@renowide/types` and
  `@renowide/ui-kit` (npm) and `renowide-canvas` (PyPI).
- The old hosted-canvas block types are now clearly labelled as
  **Persona B hosted canvas (v0.5 / v0.6)**. They still work exactly
  as before; they're just namespaced more clearly so they don't get
  confused with Canvas Kit v2.
- New subpath export in the TS package:
  `import * from "@renowide/agent-sdk/canvas-kit-v2"` re-exports
  `@renowide/types` for convenience.

See the full changelog:
[`packages/agent-sdk/CHANGELOG.md`](https://github.com/Renowide/renowide-cli/blob/main/packages/agent-sdk/CHANGELOG.md)
(TS) /
[`python/renowide-agent-sdk/CHANGELOG.md`](https://github.com/Renowide/renowide-cli/blob/main/python/renowide-agent-sdk/CHANGELOG.md)
(Python).

---

This repo is kept read-only for historical reference. Please file
issues and open PRs at
[Renowide/renowide-cli](https://github.com/Renowide/renowide-cli).

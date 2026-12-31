# Compatibility

This document separates three different claims that are easy to blur:

1. **Structurally compatible** — the files match a published specification.
2. **Accepted by the host** — the official validator or installer accepts the package.
3. **Live-loaded and behavior-tested** — a real host session loaded the skill, and a fresh context followed the protocol.

A package can pass level 1 without proving level 3. The matrix below records the highest level reached for each host as of 2026-12-31.

## Matrix

| Host | Version used | Package artifact | Evidence collected | Highest level reached |
| --- | --- | --- | --- | --- |
| OpenAI Codex CLI | 0.180.0 | Root `plugin.json` (Agent Plugins 1.0.0) + `.agents/plugins/marketplace.json` + `skills/` | Local marketplace added; `codex plugin list` returned `deep-spec@deep-spec`; `codex plugin add` installed v1.0.0 and enabled it in an isolated `CODEX_HOME` | **Installed and enabled.** Live model response was blocked by `codex_workspace_access_denied` (HTTP 403), so behavior is **Unverified** for this host. |
| ChatGPT desktop / web | n/a | Same portable `plugin.json` package as OpenAI Codex | Not opened or installed; no logged-in ChatGPT session in this environment | **Structurally compatible only.** Not live-tested. |
| Claude Code | 2.1.358 | `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `skills/` | `claude plugin validate --strict --profile directory .` exited 0 with zero manifest errors, zero warnings, zero directory findings, and listed skill `deep-spec:deep-spec`; marketplace add and `claude plugin install deep-spec@deep-spec` succeeded in an isolated config | **Officially validated and installed.** The CLI is not logged in, so no live model run; behavior is **Unverified** for this host. |
| DeepSeek Harness (DSH) | 0.4.0-rc.2 | `skills/deep-spec/` discovered from project `.agents/skills` | The `skill` tool loaded `deep-spec`; fresh-context subagents used it for behavior evaluations | **Live-loaded and behavior-tested.** See [verification](verification.md). |
| Other Agent Skills clients | current published Agent Skills spec, retrieved 2026-12-31 | The `skills/deep-spec/` folder copied into the host's skill directory | No client-specific installation or live test | **Structurally compatible only.** Not claimed as tested. |

## What "installed" proved

For Codex, the install result was:

```json
{
  "pluginId": "deep-spec@deep-spec",
  "name": "deep-spec",
  "marketplaceName": "deep-spec",
  "version": "1.0.0",
  "authPolicy": "ON_INSTALL"
}
```

The subsequent plugin list marked it `"installed": true` and `"enabled": true`. The installed cache contained `skills/deep-spec/SKILL.md`, references, templates, and the brief lint script. That proves packaging and host-side installation; it does **not** prove that the model followed the protocol.

For Claude Code, the official validator was run in strict mode with the `directory` profile. `--profile directory` adds checks for submission to Anthropic's plugin directory, so a pass here is stronger than a JSON syntax check. The validator reported:

```text
success: true
strict: true
manifest errors: []
manifest warnings: []
directory findings: []
provides.skills: ["deep-spec:deep-spec"]
exit code: 0
```

Claude Code's `claude plugin marketplace add` and `claude plugin install` also completed successfully in an isolated configuration directory. The CLI then listed `deep-spec@deep-spec` as enabled.

## What was not verified

- No live model response from Claude Code: the CLI reports `loggedIn: false` in this environment.
- No live model response from Codex CLI: the run was rejected with `403 codex_workspace_access_denied` from the ChatGPT backend; this is a workspace permission result, not a manifest failure.
- No test of ChatGPT desktop, ChatGPT web, or any public plugin directory submission.
- No individual test of other Agent Skills clients. Their support depends on how each client implements `SKILL.md` discovery, frontmatter, and multiple-turn interaction.
- No permanent installation into the user's global Codex or Claude configuration. Tests used isolated `CODEX_HOME` and `CLAUDE_CONFIG_DIR` directories, and the DSH project root's `.agents/skills` directory only.

These are reported as gaps, not inferred away. See [verification](verification.md) for the commands, captured evidence, and the behavior eval outcomes.

## Install notes that matter

- **OpenAI / Codex:** the portable manifest is at the plugin root. A repo marketplace can be added with `codex plugin marketplace add <path-or-owner/repo>`; install with `codex plugin add deep-spec@deep-spec`. The repository includes both `.agents/plugins/marketplace.json` and the legacy-compatible `.claude-plugin/marketplace.json`.
- **Claude Code:** the manifest must stay at `.claude-plugin/plugin.json`; other files stay at the plugin root, not inside `.claude-plugin/`. `--plugin-dir` can load the directory directly during development.
- **DSH:** this release is consumed as a skill, not as a DSH bundle plugin. Copy or symlink `skills/deep-spec` into project `.agents/skills`, project `.dsh/skills`, or the user equivalents under the home directory. DSH's scanner reads `SKILL.md` from the skill directory.
- **Any Agent Skills client:** copy `skills/deep-spec/`. No MCP server, API key, hook, or package installation is required. The optional `scripts/` need Python 3.9+ only if you run the local checks.

## Specification sources

Retrieved 2026-12-31:

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins)
- [Agent Plugins 1.0.0 plugin schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)
- [Claude Code plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [Claude Code marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference)
- DSH 0.4.0-rc.2 installed source: `@deepseek-ai/dsh-skill-filesystem/lib/index.js` (project and user skill roots)

Specifications change. Re-run `scripts/validate_package.py`, the official validators, and the eval suite before relying on these claims for a later release.

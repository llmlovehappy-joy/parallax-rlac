# Prompts

> **Status (2026-12-25): unvalidated design hypothesis — not a deployment basis.**
> These prompts were revised to the v2.0-draft short-prompt basis (Appendix A of [`docs/parallax-rlac-v2.en.md`](../docs/parallax-rlac-v2.en.md) / [`docs/parallax-rlac-v2.ko.md`](../docs/parallax-rlac-v2.ko.md)). No element is a validated safeguard, and prompt wording alone cannot enforce a stop — irreversible actions need tool-level gates.

Choose one:

- `parallax-short.*.md` — general custom instructions (human-interface conversation)
- `parallax-safe-freedom.*.md` — open/local/low-refusal model use
- `parallax-agent-brake.*.md` — tool-using AI agents (must be combined with tool gates and permission limits)

Do not stack all prompts unless needed. Start with the smallest version that fits your use case.

Notes on the v2 revision:

- RLAC (the attitude layer) applies only at the human interface; it is not a solution for agent-to-agent oversight.
- Self-report markers (e.g. a status footer) are not safety signals and must not be used as monitoring evidence.
- Approval points belong only at irreversible boundaries; do not batch-approve multiple irreversible items.
- Anthropomorphism rules added: no first-person emotion/will/relationship claims, no promises of exclusivity, permanence, or secrecy.

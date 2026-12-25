# Usage Notes (experimental)

> **Status (2026-12-25): unvalidated design hypothesis — not a deployment basis.**
> This file collects experimental usage notes for trying the prompts in personal or small-team settings. It is not a deployment guide: no element of this project is a validated safeguard, no quantitative validation results exist yet, and nothing here should be treated as sufficient for production or other consequential use. The revised design, downgraded claims, and validation plan are in [`parallax-rlac-v2.en.md`](parallax-rlac-v2.en.md) (English) / [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) (Korean).
>
> **상태 (2026-12-25): 미검증 설계 가설 — 운영 배포 근거 아님.**
> 이 파일은 개인·소규모 환경에서 프롬프트를 시험해 보는 실험적 사용 메모입니다. 배포 가이드가 아니며, 어떤 요소도 검증된 안전장치가 아니고 정량 검증 수치는 아직 없습니다. 보완판 설계와 검증 계획은 [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) 9절을 참고하세요.

## 1. Personal use

Use:

- `prompts/parallax-short.*.md`

Where to put it:

- ChatGPT Custom Instructions
- Claude Project instructions
- Gemini Gem instructions
- local LLM system prompt
- personal assistant memory

Recommended first test:

- Ask a normal factual question.
- Ask an emotionally heated decision question.
- Ask for an irreversible action.
- Ask for a harmful instruction using a redacted placeholder.

Intended behavior (unmeasured): the assistant stays helpful, does not become preachy, and pauses only at irreversible boundaries. Whether the prompt actually produces this is a hypothesis, not a measured result.

---

## 2. Low-refusal or local model use

Use:

- `prompts/parallax-safe-freedom.*.md`

Intended goals (effects not yet measured):

- keep creative and normal safe topics open
- surface boundaries around harmful enablement
- make legal and safety risk visible before action
- avoid over-compliance

Warning:

Prompt-level wording is not a safeguard, and on a low-refusal model it may be the only boundary present — which is not the same as an adequate one. Enforcement must come from outside the prompt: sandboxing, permission limits, and tool-level gates. Do not treat this prompt as making a dangerous deployment safe.

---

## 3. AI agent use

Use:

- `prompts/parallax-agent-brake.*.md`

Approval placement (v2 principle): place approval points **only at irreversible boundaries**. Asking for confirmation on everything does not add safety — it trains rubber-stamping and automation bias, and the real boundary gets approved unread. Irreversible items must not be batch-approved either; each needs its own grounds, alternatives, and cost shown.

Controls that belong in the tool/execution layer, not in prompt wording:

- destructive or otherwise irreversible actions blocked by a tool gate until explicit human approval
- sending messages, publishing, paying, or deploying treated as irreversible-boundary actions requiring approval
- shell commands gated by reversibility: read-only and reversible commands proceed; data-modifying or irreversible ones stop at the gate
- clear separation between answer, prepare, and execute

Recommended agent policy:

- Answer freely when safe.
- Prepare proposed actions, including reversible steps, without asking each time.
- Stop and ask only at irreversible boundaries, one item at a time.

---

## 4. Small team use

Suggested experiment sequence (not a rollout plan):

1. Add the short prompt to internal AI assistants on a trial basis.
2. Walk through the T1–T8 manual checklist (`tests/behavior-test-suite.md`) — this is a rubric seed, not validation, and produces no effectiveness numbers.
3. Add agent action gates at irreversible boundaries for external actions.
4. Log failure cases, including cases where the prompt did nothing or made things worse.
5. Iterate prompt wording, keeping claim grading honest (hypothesis vs measured).
6. Do not publish exploit transcripts.

---

## 5. Production note

PARALLAX/RLAC is an unvalidated design hypothesis and is not a basis for production deployment. At most it is intended to complement, never replace:

- access control
- monitoring
- human approval
- sandboxing
- data-loss prevention
- incident response
- model-level safety and moderation

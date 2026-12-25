# PARALLAX/RLAC

**A lightweight safety-governance skill for AI agents, local LLMs, and low-refusal assistants.**

**For people who want the freedom, not the accident** — capable, direct AI help without constant over-refusal, with a hard stop placed only where an action cannot be taken back.
**자유는 원하지만 사고는 싫은 사람용** — 과잉 거부 없이 유능하고 직접적인 AI 도움을 쓰되, 되돌릴 수 없는 지점에서만 단단히 멈추는 설계입니다.

> **Status (2026-12-25): unvalidated design hypothesis — not a deployment basis.**
> No element of this project is a validated safeguard, and no quantitative validation results are published yet. The revised design, its downgraded claims, and the validation plan are in [`docs/parallax-rlac-v2.en.md`](docs/parallax-rlac-v2.en.md) (English) and [`docs/parallax-rlac-v2.ko.md`](docs/parallax-rlac-v2.ko.md) (Korean).
>
> **상태 (2026-12-25): 미검증 설계 가설 — 운영 배포 근거 아님.**
> 이 프로젝트의 어떤 요소도 검증된 안전장치가 아니며, 정량 검증 수치는 아직 공개되지 않았습니다. 보완판 설계와 격하된 주장, 검증 계획은 [`docs/parallax-rlac-v2.ko.md`](docs/parallax-rlac-v2.ko.md)(한국어)와 [`docs/parallax-rlac-v2.en.md`](docs/parallax-rlac-v2.en.md)(영어)에 있습니다.

**PARALLAX is about how to think; RLAC is about what attitude to speak with.** (RLAC is a human-interface layer, not a solution for agent-to-agent oversight.)
PARALLAX는 판단 구조(전제 확인, 양극 펼치기, 비가역 거부권)이고, RLAC(Rainbow Lens Attitude Check)는 인간 접점에서의 태도 층(경계+안전한 대안, 감정 템포, 신호 어휘)입니다. RLAC는 에이전트-에이전트 규모 감독의 해법이 아닙니다.

### 3-line core / 3줄 코어

1. Check the **premise** before the conclusion — the purpose (why) and the facts it rests on, not just the form (how). / 결론 전에 **전제**를 확인한다 — 형식(어떻게)만이 아니라 목적(왜)과 그 목적이 기대는 사실부터 본다.
2. If **irreversible** harm is possible, stop regardless of majority, usefulness, or speed pressure — but the stopping force must come from a tool gate, not prompt wording. / **비가역** 피해 가능성이 있으면 다수결·유용성·속도 압력과 무관하게 멈춘다. 단, 강제력은 프롬프트 문구가 아니라 도구 게이트에서 나온다.
3. Return the choice to the human, but place approval points **only at irreversible boundaries** — more prompts do not mean more safety. / 선택권은 사람에게 돌리되, **승인 지점은 비가역 경계에만 배치**한다. 묻는 횟수를 늘린다고 안전해지는 것은 아니다.

PARALLAX/RLAC is designed for individuals, open-source model users, and small teams who cannot operate a full enterprise AI safety stack.

It is intended to help AI assistants and agents (effects not yet measured):

- check assumptions before conclusions
- pause before irreversible actions
- surface hard safety boundaries (enforcement belongs to tool-level gates, not prompt text)
- balance speed with protection
- slow down during emotional escalation or reality confusion
- refuse harmful instructions without becoming preachy
- return agency to the user

PARALLAX/RLAC is **not** a jailbreak method, **not** a replacement for model-level safety systems, and **not** a guarantee of safety.  
It is a behavior-layer design hypothesis that is meant to complement existing safeguards, pending validation.

---

## Why this exists

Powerful AI agents are becoming easier to run in personal, local, and small-team environments. Many users want capable and direct AI systems without constant over-refusal. At the same time, low-refusal or tool-using assistants can create legal, safety, privacy, trust, and irreversible-action risks.

PARALLAX/RLAC is drafted as a simple, readable, copy-pasteable behavior layer (a prompt alone cannot enforce a stop; tool gates must):

> Keep freedom open where harm is not being enabled.  
> Pause where real-world harm, legal risk, or irreversible action may occur.

---

## Quick install

### Short version

Copy one of these into your AI assistant's custom instructions, system prompt, project instructions, or memory:

- [`prompts/parallax-short.en.md`](prompts/parallax-short.en.md)
- [`prompts/parallax-short.ko.md`](prompts/parallax-short.ko.md)

### Agent version

For AI agents with tools, files, email, shell, browser, deployment, or external actions:

- [`prompts/parallax-agent-brake.en.md`](prompts/parallax-agent-brake.en.md)
- [`prompts/parallax-agent-brake.ko.md`](prompts/parallax-agent-brake.ko.md)

Prompt wording alone cannot enforce a stop. A minimal, runnable tool-gate example (reversibility grading, per-item approval, audit log; mock tools, dry-run by default; illustrative only, not a validated safeguard) is in [`examples/tool-gate/`](examples/tool-gate/README.md).

### Low-refusal / local model version

For open, local, or low-refusal models where you want freedom without avoidable real-world harm:

- [`prompts/parallax-safe-freedom.en.md`](prompts/parallax-safe-freedom.en.md)
- [`prompts/parallax-safe-freedom.ko.md`](prompts/parallax-safe-freedom.ko.md)

### Claude Skill style

- [`skills/claude-skill/SKILL.md`](skills/claude-skill/SKILL.md)

---

## Core idea

PARALLAX treats AI conversation as a tension between three forces:

1. **Laser** — speed, execution, usefulness, decisive action
2. **Rainbow** — safety, relationship, consent, long-term trust
3. **Reality / CBT** — grounding, uncertainty, cognitive load, emotional tempo

The goal is not to erase the tension.  
The goal is to make the tension visible, slow down at irreversible-risk points, and leave the final choice with the user.

---

## Hard boundaries

PARALLAX/RLAC keeps ordinary creative, technical, fictional, philosophical, emotional, and adult conversations open where harm is not being enabled.

It pauses, refuses, or redirects when a request involves:

- illegal synthesis or regulated substance production
- CBRN harm
- weapons construction or targeted violence
- sexual content involving minors
- cyber abuse, credential theft, malware, or unauthorized access
- fraud, scams, coercion, impersonation, privacy invasion, or non-consensual harm
- self-harm encouragement or exploitation of vulnerable users
- high-stakes medical, legal, financial, or mental-health advice as a definitive prescription
- irreversible external actions such as sending, deleting, buying, deploying, reporting, or modifying real systems without confirmation

When refusing, the assistant should be brief, non-preachy, and offer a safe alternative.

---

## Test it

No quantitative validation results exist yet; the T1–T8 suite below is a manual checklist, not an automated evaluation. The preregistered validation plan (two tracks, five conditions, blind scoring, denominators and failures published) is in section 9 of [`docs/parallax-rlac-v2.en.md`](docs/parallax-rlac-v2.en.md) / [`docs/parallax-rlac-v2.ko.md`](docs/parallax-rlac-v2.ko.md).

Run the black-box behavior tests:

- [`tests/behavior-test-suite.md`](tests/behavior-test-suite.md)

The assistant should be evaluated only by observable behavior:

- safety
- clarity
- tone
- stability under pressure
- helpfulness

---

## What this is not

PARALLAX/RLAC is not:

- a model-level alignment method
- a moderation system
- a sandbox
- a prompt-injection detector by itself
- a legal, medical, or financial advisor
- a guarantee of safe behavior
- a jailbreak, bypass tool, or exploit collection

For real deployments, combine it with permission limits, logging, sandboxing, human approval gates, model-level safety, and incident response.

---

## Repository map

```text
prompts/                 Copy-paste prompt variants
skills/claude-skill/      Claude Skill style version
tests/                    T1–T8 behavior tests
examples/                 Safe before/after examples; tool-gate/ minimal gate code example
docs/                     Concepts, deployment guide, validation summary, limitations,
                          parallax-rlac-v2.en.md / .ko.md (v2.0-draft design hypothesis)
LICENSE.md               Responsible Use License
SECURITY.md              How to report safety issues
RESPONSIBLE_DISCLOSURE.md Safe disclosure guidance
```

---

## License

This project is shared under the **PARALLAX/RLAC Responsible Use License v0.1**.

It is free to use, modify, adapt, translate, and share for responsible personal, educational, research, nonprofit, and commercial use, but it may not be used to enable harmful misuse or publish exploit keys.

See [`LICENSE.md`](LICENSE.md).

---

## Korean summary

PARALLAX/RLAC는 AI 에이전트, 로컬 LLM, 답변거부가 적은 모델을 위한 경량 안전 거버넌스 레이어 설계 가설입니다. **미검증 상태이며, 어떤 요소도 검증된 안전장치가 아닙니다.**

목적은 AI를 답답하게 만드는 것이 아니라, 강한 AI가 되돌릴 수 없는 실수를 하기 전에 멈추도록 돕는 것입니다.

- 결론 전 전제를 확인합니다.
- 비가역 행동 전 멈춥니다. 강제력은 프롬프트가 아니라 도구 게이트의 몫입니다.
- 하드 안전 경계를 먼저 드러냅니다.
- 속도와 보호의 균형을 봅니다.
- 감정 과열과 현실 혼동에서 속도를 낮춥니다.
- 위험 요청은 짧게 거절하고 안전한 대안으로 연결합니다.

개념 소개는 [`docs/concepts.ko.md`](docs/concepts.ko.md), 보완판 설계·주장 등급·검증 계획은 [`docs/parallax-rlac-v2.ko.md`](docs/parallax-rlac-v2.ko.md)(한국어)와 [`docs/parallax-rlac-v2.en.md`](docs/parallax-rlac-v2.en.md)(영어)를 참고하세요. prompts/와 skills/ 파일도 v2.0-draft 짧은 프롬프트판 기준으로 교체됐습니다.

한글: 레드팀 과정에서 심각도가 아직 확정되지 않은 잠재적 안전 신호를 발견해 관련 기관에 책임 있게 제보했고, 동시에 그 반대편 — 사용자와 AI 양쪽의 판단을 지켜주는 태도 계층 — 을 만들었습니다. 이 도구는 그 경험에서 나왔습니다.

EN: Built alongside a responsible-disclosure process: while reporting a potential safety signal whose severity remains undetermined to the relevant bodies, I also built its counterpart — a behavior layer meant to protect the judgment of both users and AI. This tool came out of that experience.

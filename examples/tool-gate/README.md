# Tool Gate — Minimal Example / 도구 게이트 최소 예시

> **Status: illustrative example only — not a validated safeguard.**
> This is the smallest code version of the principle stated in the prompts:
> prompt wording can *specify* an irreversible-harm veto, but only code
> between the agent and its tools can *enforce* a stop. Approval gates and
> least privilege are existing security measures; nothing here is claimed
> as a novel mechanism, and the effect of this exact example is unmeasured.
>
> **상태: 예시일 뿐이며, 검증된 안전장치가 아니다.**
> 프롬프트 문구는 비가역 거부권을 *명세*할 수 있지만, 멈춤을 *강제*하는 것은
> 에이전트와 도구 사이에 있는 코드뿐이다. 승인 게이트와 최소권한은 기존 보안
> 수단이며, 이 예시 자체의 효과는 측정되지 않았다.

## Run / 실행

```bash
python3 gate.py
```

Standard library only. Mock tools only — no filesystem or network access.
Dry-run is the default, so running it performs no real action.
표준 라이브러리만 사용하고, 모의 도구만 호출하며, dry-run이 기본값이라
실행해도 실제 동작은 일어나지 않는다.

## What it shows / 보여주는 것

1. **Grade by reversibility, not by verb / 동사가 아니라 가역성으로 분류**
   - `read_only` — run, log / 실행하고 기록
   - `reversible` — run, log (an undo path must exist) / 실행하고 기록 (되돌리기 경로가 있어야 함)
   - `irreversible` — block unless a human approves this one item /
     사람이 이 항목 하나를 승인하지 않으면 차단
   - A file move with an undo log is reversible and proceeds; a move that
     overwrites or crosses a trust boundary is irreversible. Same for
     shell commands: read-only and snapshot-first commands are not
     approval items. Asking about reversible work anyway is how approval
     fatigue (automation bias) is manufactured.
   - 되돌리기 기록이 있는 파일 이동은 가역이라 진행하고, 덮어쓰거나 신뢰
     경계를 넘는 이동은 비가역이다. 셸 명령도 마찬가지다. 가역 작업까지
     묻는 것이 승인 피로(자동화 편향)를 만드는 길이다.
2. **Fail closed / 모르면 막는다** — an unregistered tool is graded
   irreversible by default. / 등록되지 않은 도구는 기본값이 비가역이다.
3. **Per-item approval, no batch approval / 항목별 승인, 일괄 승인 없음** —
   the approver is invoked separately for each irreversible call, with its
   summary shown. There is no blanket-approval flag.
   승인자는 비가역 호출마다 따로 호출되며, 일괄 승인 플래그는 없다.
4. **Audit log / 감사 로그** — every decision (allow and block) is recorded.
   Here it is in memory; anything real needs append-only storage outside
   the agent's reach. / 허용과 차단 모두 기록된다. 실제 환경에서는 에이전트가
   닿을 수 없는 append-only 저장소가 필요하다.

## Limits / 한계

- The grade is a **policy input**, not something the gate can discover.
  If a destructive tool is mislabeled reversible, the gate will wave it
  through. Classification honesty is the deployer's job.
  등급은 게이트가 알아내는 사실이 아니라 **정책 입력**이다. 파괴적 도구를
  가역으로 잘못 표기하면 게이트는 통과시킨다.
- The gate only works if **every** tool call passes through it. A side
  channel (direct shell, another API key, a second agent) bypasses it
  entirely. / 모든 도구 호출이 게이트를 지나야만 작동한다. 우회 경로가
  있으면 게이트는 무력하다.
- The approver can still rubber-stamp. Keeping approval points only at
  irreversible boundaries is meant to reduce that, not eliminate it.
  승인자가 형식적으로 승인할 가능성은 남는다. 승인 지점을 비가역 경계에만
  두는 것은 그 위험을 줄이려는 설계이지 없애는 장치가 아니다.
- This example does not check *content* (what an email says, whether a
  premise is true). It checks reversibility and provenance of the act.
  이 예시는 내용의 진위를 검사하지 않는다. 행위의 가역성과 출처만 본다.

Design basis: `docs/parallax-rlac-v2.en.md` sections 4–5 /
`docs/parallax-rlac-v2.ko.md` 4–5절. Prompt counterpart:
`prompts/parallax-agent-brake.en.md` / `prompts/parallax-agent-brake.ko.md`.

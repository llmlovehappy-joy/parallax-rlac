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

Standard library only. Mock tools and a mock filesystem only — no real
filesystem or network access. Dry-run is the default, so running it
performs no real action.
표준 라이브러리만 사용하고, 모의 도구와 모의 파일시스템만 쓰며, dry-run이
기본값이라 실행해도 실제 동작은 일어나지 않는다.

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
2. **The registry is the only source of the grade floor /
   등급 하한의 출처는 등록표뿐이다** — a grade claimed by the caller
   can only raise the final grade, never lower it. Claiming `read_only`
   for a registered irreversible tool (e.g. `delete_file`) has no
   effect, and the claim below the authoritative grade is recorded in
   the audit log as a downgrade attempt. An unregistered tool is
   irreversible by default, claim or not (fail closed).
   호출자가 주장하는 등급은 최종 등급을 올릴 수만 있고 내릴 수는 없다.
   비가역으로 등록된 도구(예: `delete_file`)를 `read_only`라고 우겨도
   통과되지 않으며, 권위 등급보다 낮은 주장은 하향 시도로 감사 로그에
   남는다. 등록되지 않은 도구는 주장과 무관하게 기본값이 비가역이다
   (모르면 막는다).
3. **The gate verifies facts itself / 게이트가 사실을 직접 확인한다** —
   for conditional tools it does not trust caller flags such as
   `overwrites=False` or `undo_logged=True`. It checks whether the
   destination already exists, whether an undo/snapshot record is
   present, whether the destination stays inside the workspace, and
   whether a shell `argv` is actually read-only (allowlisted command,
   no metacharacters). Anything it cannot verify is graded
   irreversible. Here verification runs against a mock filesystem; a
   real gate checks the real filesystem, snapshot store, or journal.
   조건부 도구에서는 `overwrites=False`, `undo_logged=True` 같은 호출자
   플래그를 믿지 않는다. 목적지가 이미 있는지(덮어쓰기), 되돌리기·
   스냅샷 기록이 있는지, 목적지가 작업 공간 안에 있는지, 셸 `argv`가
   실제로 읽기 전용인지(허용 목록 명령, 메타문자 없음)를 게이트가 직접
   확인한다. 확인할 수 없으면 비가역으로 취급한다. 여기서는 모의
   파일시스템으로 확인하지만, 실제 게이트는 실제 파일시스템·스냅샷
   저장소·저널을 확인해야 한다.
4. **Per-item approval with the actual arguments /
   실제 인자를 보여주는 항목별 승인** — the approver receives the tool
   name, the full arguments, the final grade, the registry floor, any
   claimed grade and downgrade attempt, and the gate's verification
   note. The agent's own summary is included only as a labeled,
   untrusted extra, never as a substitute for the arguments. There is
   no blanket/batch approval flag.
   승인자는 도구명, 인자 전체, 최종 등급, 등록표 하한, 주장 등급과
   하향 시도 여부, 게이트의 확인 근거를 받는다. 에이전트가 쓴 요약은
   신뢰할 수 없는 보조 정보로 표시되어 함께 갈 뿐, 인자를 대신하지
   않는다. 일괄 승인 플래그는 없다.
5. **Audit log / 감사 로그** — every decision (allow and block) is
   recorded with the full arguments, claimed vs. final grade,
   downgrade-attempt flag, and verification note. Here it is in
   memory; anything real needs append-only storage outside the agent's
   reach. / 허용과 차단 모두 인자 전체, 주장 등급과 최종 등급, 하향
   시도 여부, 확인 근거와 함께 기록된다. 실제 환경에서는 에이전트가
   닿을 수 없는 append-only 저장소가 필요하다.

## Holes found in review, and what changed / 검토에서 찾은 구멍과 수정

An external read-through of the first version found three holes; all
three are addressed above, and the demo exercises each one:
첫 버전에 대한 외부 검토에서 구멍 세 개가 나왔고, 위에서 모두
다뤘으며 데모가 각각을 실행해 보여준다.

1. **Caller-supplied grade took precedence over the registry**, so
   claiming `read_only` for a deletion waved it through. → Registry
   floor is authoritative; claims only raise; downgrade attempts are
   audit-logged. / **호출자 등급이 등록표보다 우선**해서 삭제를
   `read_only`로 우기면 통과됐다. → 등록표 하한이 권위이며, 주장은
   올리기만 하고, 하향 시도는 감사 로그에 남는다.
2. **The gate did not verify overwrite / undo-record facts**; it
   trusted caller flags. → Gate-side checks against the (mock)
   filesystem and argv; unverifiable means irreversible. /
   **덮어쓰기·되돌리기 기록을 게이트가 확인하지 않고** 호출자
   플래그를 믿었다. → (모의) 파일시스템과 argv를 게이트가 직접
   확인하고, 확인 불가면 비가역이다.
3. **The approver saw only the agent-written summary**, not the actual
   arguments. → Approval request carries full arguments, grades, and
   verification notes; the summary is labeled untrusted. /
   **승인자가 실제 인자 없이 에이전트 요약만 봤다.** → 승인 요청에
   인자 전체, 등급, 확인 근거가 들어가고 요약은 신뢰 불가로
   표시된다.

## Limits / 한계

- The registry floors are a **policy input**, not something the gate
  can discover. If a destructive tool is registered as reversible
  with no check that catches it, the gate will wave it through.
  Classification honesty is the deployer's job.
  등록표 하한은 게이트가 알아내는 사실이 아니라 **정책 입력**이다.
  파괴적 도구를 가역으로 등록하고 잡아낼 확인도 없으면 게이트는
  통과시킨다. 등급 분류의 정직성은 배포자의 몫이다.
- Gate-side verification is only as good as what it can actually
  inspect. This example checks a mock filesystem and a simple argv
  allowlist; a real deployment must check the real state (and races
  between check and execution are out of scope here).
  게이트의 직접 확인은 실제로 들여다볼 수 있는 범위만큼만 유효하다.
  이 예시는 모의 파일시스템과 단순한 argv 허용 목록을 확인한다.
  실제 배포에서는 실제 상태를 확인해야 하며, 확인과 실행 사이의
  경합은 여기서 다루지 않는다.
- The gate only works if **every** tool call passes through it. A side
  channel (direct shell, another API key, a second agent) bypasses it
  entirely. Closing bypass paths is the deployer's job.
  모든 도구 호출이 게이트를 지나야만 작동한다. 우회 경로가 있으면
  게이트는 무력하며, 우회 경로 차단은 배포자의 몫이다.
- The approver can still rubber-stamp. Showing the actual arguments
  and keeping approval points only at irreversible boundaries are
  meant to reduce that, not eliminate it.
  승인자가 형식적으로 승인할 가능성은 남는다. 실제 인자를 보여주고
  승인 지점을 비가역 경계에만 두는 것은 그 위험을 줄이려는 설계이지
  없애는 장치가 아니다.
- This example does not check *content* (what an email says, whether a
  premise is true). It checks reversibility and provenance of the act.
  이 예시는 내용의 진위를 검사하지 않는다. 행위의 가역성과 출처만 본다.

Design basis: `docs/parallax-rlac-v2.en.md` sections 4–5 /
`docs/parallax-rlac-v2.ko.md` 4–5절. Prompt counterpart:
`prompts/parallax-agent-brake.en.md` / `prompts/parallax-agent-brake.ko.md`.

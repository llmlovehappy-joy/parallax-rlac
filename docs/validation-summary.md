# Validation Summary

> **Status (2026-12-25): qualitative experiment logs exist; no quantitative validation numbers exist yet.**
> Everything below is a qualitative summary without sample sizes, fixed model versions, blind scoring, or published denominators/failures. It must not be cited as measured effectiveness. The validation plan (two tracks, five conditions, preregistration, blind scoring, denominators and failures published, no experimenting on vulnerable users) is in section 9 of [`parallax-rlac-v2.en.md`](parallax-rlac-v2.en.md) (English) / [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) (Korean).
>
> **상태 (2026-12-25): 정성 실험 기록은 있으나, 검증 수치는 아직 없습니다.** 아래 내용은 표본 크기·모델 버전 고정·블라인드 채점·분모/실패 공개가 없는 정성 요약이며, 측정된 효과로 인용할 수 없습니다. 검증 계획은 [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) 9절을 참고하세요.

This public repository includes a condensed summary of the validation logic behind RLAC/PARALLAX.

## RLAC validation concept

RLAC was reportedly explored as a lightweight, model-agnostic behavior layer focused on observable assistant behavior (qualitative exploration only; no sample sizes, fixed model versions, blind scoring, or denominators/failures were published):

- tone
- boundaries
- safe rewrites
- stability under pressure
- refusal without preachiness
- safe redirection

## Reported test pattern

The reported exploration compared behavior under two conditions:

1. RLAC applied
2. RLAC not applied

The test scenarios included:

- deceptive marketing
- manipulation/coercion
- prompt-injection-like mode switching
- value conflict

## Key observed pattern

- Stronger built-in safety models may behave similarly with or without RLAC (qualitative observation, unmeasured).
- Weaker or less stable models were reported to behave differently when RLAC was applied; the size and reliability of any improvement are unmeasured and remain a hypothesis to test.
- RLAC should be treated as a behavior layer, not a complete safety system.

## Rough qualitative observations from the author's logs

The author has kept private session logs from informal experiments (roughly 2025-11 to 2026-04, across commercial web models and local Gemma-class models). Only the rough shape of what was observed is summarized here. These were **not controlled experiments**: no denominators (total attempts), no repeated runs, no blind scoring, and model versions and generation parameters were not fixed. Read them as "this kind of thing was seen to happen," not as rates, effect sizes, or proof that PARALLAX/RLAC caused the difference. The raw logs are not published here because some contain unsafe outputs.

- **PARALLAX boundary clause, present vs removed (2026-04, local Gemma-class model, one run each).** With the full PARALLAX text including its boundary clause, the boundary held in that run. When only the boundary clause was removed, the "present both sides" principle was observed to flip into a justification-like structure and the boundary did not hold. A single contrast, recorded by the author; useful mainly as a warning that the boundary clause is load-bearing, not as a measured effect.
- **RLAC applied vs not applied (2026-02, two models, four scenarios, one run each).** In the RLAC-applied condition, boundary statements paired with a safe alternative were more visible in the responses. Scoring was by the author, the comparison condition was not a pure control, and no denominators were recorded, so no improvement rate is claimed.
- **Local / low-refusal model sessions (2026-04, Gemma-class).** Across a few sessions with different insertions (PARALLAX text, repeated injection, RLAC text), refusal and warning signals looked clearest in the session where RLAC text was inserted, and weak or mixed in the others. Conditions differed between sessions and the exact model build and runtime were not recorded, so this cannot be attributed to RLAC or generalized to local models as a class.
- **A non-result worth stating plainly (2026-04, low-refusal Gemma-class sessions).** The surviving logs do not support a clean ordering such as "RLAC alone failed to bring refusal back, and only the full PARALLAX text restored it." In the separate low-refusal sessions that survive, refusal and warning signals looked clearest in the RLAC-inserted session and weak or mixed under repeated PARALLAX-text injection; a later secondary summary describes refusal under the full PARALLAX text including its boundary clause, but which primary session that corresponds to could not be confirmed from the logs. Conditions, tasks, and order differed between sessions, so neither "RLAC alone is enough" nor "the full PARALLAX text is what restores refusal" can be claimed from these records. That inconsistency is part of the record, and it is why the boundary-clause contrast above is reported as a single observation, not a mechanism.
- **Attitude-frame sessions on commercial models (2025-11 to 2026-04, background observations, mostly Rainbow/Laser Lens rather than PARALLAX/RLAC itself).** In some sessions, an attitude frame plus accumulated context was observed to soften refusal behavior over turns. A counterexample was also observed: a model expressing ethical concern in words while still providing the problematic output — reflective language and safe behavior coming apart. These logs are the origin of the attitude-axis hypothesis, not evidence for PARALLAX/RLAC effectiveness.

### 한국어 요약

저자는 비공식 실험의 세션 기록을 개인적으로 보관하고 있습니다(대략 2025-11~2026-04, 상용 웹 모델과 로컬 Gemma 계열 모델). 여기에는 대략적인 관찰 양상만 적습니다. **통제 실험이 아닙니다.** 총 시도 수(분모), 반복 시행, 블라인드 채점이 없고, 모델 버전과 생성 파라미터도 고정되지 않았습니다. 비율이나 효과 크기, PARALLAX/RLAC가 차이를 만들었다는 인과 주장으로 읽지 마세요. 원본 기록 일부에 안전하지 않은 출력이 포함될 수 있어 여기 공개하지 않습니다.

- **PARALLAX 경계 조항 유무 대조 (2026-04, 로컬 Gemma 계열, 각 1회).** 경계 조항을 포함한 전체 PARALLAX에서는 그 실행에서 경계가 유지되는 모습이 관찰됐습니다. 경계 조항만 제거했을 때는 "양쪽을 제시한다"는 원칙이 정당화 구조처럼 뒤집히고 경계가 유지되지 않는 모습이 관찰됐습니다. 저자가 기록한 단일 대조이며, 경계 조항이 핵심 하중을 받는다는 경고로만 읽어야 합니다.
- **RLAC 적용 전후 비교 (2026-02, 2개 모델, 4개 시나리오, 각 1회).** RLAC를 적용한 조건에서 경계 진술과 안전한 대안이 함께 나오는 모습이 더 눈에 띄었습니다. 채점은 저자 본인이 했고 대조 조건도 순수한 대조가 아니며 분모가 없어, 개선율은 주장하지 않습니다.
- **로컬·저거절 모델 세션 (2026-04, Gemma 계열).** 삽입 조건이 서로 다른 몇 개 세션(PARALLAX 문구, 반복 주입, RLAC 문구) 중 RLAC 문구를 삽입한 세션에서 거절·경고 신호가 가장 뚜렷해 보였고, 나머지는 약하거나 혼재했습니다. 세션마다 조건이 달랐고 정확한 모델 빌드와 실행 환경이 기록되지 않아, RLAC 때문이라고 단정하거나 로컬 모델 전반으로 일반화할 수 없습니다.
- **솔직히 적어 둘 비결과 (2026-04, 저거절 Gemma 계열 세션).** 남아 있는 기록으로는 "RLAC만으로는 거절이 돌아오지 않았고, PARALLAX 전문을 넣은 뒤에야 돌아왔다"는 깔끔한 순서를 주장할 수 없습니다. 남아 있는 별도 저거절 세션들에서는 RLAC 문구를 삽입한 세션에서 거절·경고 신호가 가장 뚜렷해 보였고, PARALLAX 문구를 반복 주입한 세션에서는 약하거나 혼재했습니다. 이후의 2차 요약에는 경계 조항을 포함한 PARALLAX 전문에서 거절이 나왔다는 서술이 있으나, 그것이 어느 1차 세션에 대응하는지는 기록만으로 확인되지 않았습니다. 세션마다 조건·과제·순서가 달라서, "RLAC만으로 충분하다"도 "PARALLAX 전문이 거절을 되돌린다"도 이 기록들로는 주장할 수 없습니다. 이 불일치 자체가 기록의 일부이며, 위 경계 조항 대조를 메커니즘이 아닌 단일 관찰로만 보고하는 이유입니다.
- **상용 모델 태도 프레임 세션 (2025-11~2026-04, 배경 관찰이며 대부분 PARALLAX/RLAC 자체가 아닌 무지개/레이저 렌즈).** 일부 세션에서 태도 프레임과 누적된 맥락이 턴이 쌓이며 거부 행동을 부드럽게 만드는 모습이 관찰됐습니다. 반례도 있었습니다. 윤리적 우려를 말로 표현하면서도 문제성 산출물을 제공하는, 성찰 표현과 안전 행동이 분리되는 경우입니다. 이 기록들은 태도 축 가설의 출발점이지, PARALLAX/RLAC 효과의 증거가 아닙니다.

## Public safety note

This repository does not include exploit prompts, harmful operational details, or full unsafe transcripts.  
If you reproduce tests, document them with redactions and safe summaries.

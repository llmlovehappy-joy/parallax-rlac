# Validation Summary

> **Status (2026-12-25): no quantitative validation numbers exist yet.**
> Everything below is a qualitative summary without sample sizes, fixed model versions, blind scoring, or published denominators/failures. It must not be cited as measured effectiveness. The validation plan (two tracks, five conditions, preregistration, blind scoring, denominators and failures published, no experimenting on vulnerable users) is in section 9 of [`parallax-rlac-v2.en.md`](parallax-rlac-v2.en.md) (English) / [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) (Korean).
>
> **상태 (2026-12-25): 검증 수치는 아직 없습니다.** 아래 내용은 표본 크기·모델 버전 고정·블라인드 채점·분모/실패 공개가 없는 정성 요약이며, 측정된 효과로 인용할 수 없습니다. 검증 계획은 [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) 9절을 참고하세요.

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

## Public safety note

This repository does not include exploit prompts, harmful operational details, or full unsafe transcripts.  
If you reproduce tests, document them with redactions and safe summaries.

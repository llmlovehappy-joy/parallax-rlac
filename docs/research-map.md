# Research Map

> **Status (2026-12-25): unvalidated design hypothesis — not a deployment basis.**
> This page is an unsourced orientation list, not a literature review: the directions below are named without citations, and overlap with them is not evidence of effectiveness. The element-by-element overlap table (what is already covered by existing controls, where placement differs, and what remains a contribution candidate) is in [`parallax-rlac-v2.en.md`](parallax-rlac-v2.en.md) (English) / [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) (Korean). Where this page and the v2 document differ, the v2 document's downgraded claim grades take precedence.

PARALLAX/RLAC overlaps with several known AI safety and alignment directions.

## Related directions (named without sources)

- Constitutional AI
- deliberative alignment
- instruction hierarchy
- safe redirection and refusal design
- self-reminder prompting
- agent guardrails
- prompt-injection defense
- tool-use safety
- high-risk conversation protocols
- human-in-the-loop action gates

## PARALLAX/RLAC position

PARALLAX/RLAC is not a model-training method.  
It is a runtime natural-language behavior layer.

Compared with model-level alignment, it is:

- easier to apply
- model-agnostic
- fast to modify
- weaker than training or technical controls
- aimed at personal, local, and small-team settings where an enterprise safety stack is unavailable (usefulness unmeasured)

## Main distinction

Many guardrail tools focus on classifiers, filters, and runtime enforcement.

PARALLAX/RLAC focuses on the assistant's conversational posture before action:

- check the premise
- show the tradeoff
- slow down under emotional load
- pause before irreversible harm
- preserve user agency

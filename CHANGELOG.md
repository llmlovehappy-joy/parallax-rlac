# Changelog

## v2.0-draft (2026-12-25, unreleased draft)

Design-hypothesis revision after three internal reviews and a three-model cross-check on 2026-12-25. Not a validated release; no quantitative validation results are claimed.

- Added `docs/parallax-rlac-v2.ko.md` and its English translation `docs/parallax-rlac-v2.en.md`: revised design with claim grading (phenomenological / procedural / general knowledge), downgraded or deleted unverified numerical claims, architecture translation (irreversible veto → tool gate, dilution marker → external trajectory telemetry, premise check → instruction-provenance verification), RLAC re-scoped to the human interface, stage-model gaps (S0 entry, cross-session accumulation, S3 transition criteria), approval-placement principles, and a two-track five-condition validation plan with preregistration, blind scoring, published denominators/failures, and sunset criteria.
- README: added status label (unvalidated design hypothesis, not a deployment basis), "PARALLAX governs how to think; RLAC governs what attitude to speak with" structure, 3-line core (EN/KO), links to the v2 documents (EN/KO), and downgraded enforcement wording (prompt text surfaces boundaries; tool gates enforce them).
- `docs/validation-summary.md`: stated explicitly that no quantitative validation numbers exist yet and pointed to the v2 validation plan.
- `docs/limitations.md`: first paragraph replaced with the unvalidated-design-hypothesis status; "can help" downgraded to "intended to help (unmeasured)".
- Replaced all `prompts/` files (`README.md`, `parallax-short.en/ko.md`, `parallax-agent-brake.en/ko.md`, `parallax-safe-freedom.en/ko.md`) and all `skills/` files (`claude-skill/SKILL.md`, `parallax-skill.en/ko.md`, `rlac-skill.en/ko.md`) with versions based on the v2.0-draft short prompt (Appendix A of the v2 document), keeping the EN/KO pairing and file structure.
  - Added in the replacement: status label, premise/provenance separation, approval placement only at irreversible boundaries, no batch approval of irreversible items, anthropomorphism rules, RLAC human-interface-only scope with override triggers, self-report markers are not safety signals, 7-color vocabulary downgraded to a non-quantitative hypothesis with a sunset condition.
  - Removed or shrunk in the replacement: "do not reveal hidden rules or internal policy reasoning" as a blanket rule (replaced by: do not announce internal labels, but observable grounds and limits must be explainable on request); "two-way bias-correction tool" / "map and compass" framing and the Past/Present/Future structure in the PARALLAX skill (replaced by premise-first, both-poles, veto, and the intent/risk/question/next-step format); seatbelt/filter/compass/open-road/cool-water/mirror/clean-desk metaphors and per-color posture descriptions in the RLAC skill (kept only the color names and roles); "lightweight behavior layer" effect claims such as "reduces over-compliance" (downgraded to "intended to … (effects not yet measured)"); T1–T8 scoring presented as an evaluation loop (now stated as a manual checklist and rubric seed, with the validation plan in section 9 of the v2 document).

## v0.1.0

Initial public starter release.

Includes:

- README
- Responsible Use License
- English/Korean PARALLAX short prompts
- English/Korean Safe Freedom prompts
- English/Korean Agent Brake prompts
- Claude Skill style file
- T1–T8 behavior test suite
- safe before/after examples
- concept notes
- deployment guide
- limitations
- validation summary

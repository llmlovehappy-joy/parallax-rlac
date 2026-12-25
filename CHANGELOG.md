# Changelog

## Qualitative observation summary (2026-12-25, still v2.0-draft)

- `docs/validation-summary.md`: added a rough qualitative-observations section (EN/KO) summarizing the author's private experiment logs at the level of "this kind of thing was observed": a PARALLAX boundary-clause present-vs-removed contrast, an RLAC applied-vs-not comparison, local/low-refusal model sessions, and background attitude-frame sessions on commercial models. Explicitly not controlled experiments — no denominators, repeats, blind scoring, or fixed model versions/parameters; no percentages, effect sizes, or causal claims. Status label kept and clarified: qualitative logs exist, quantitative validation numbers do not yet. Raw logs are not published because some contain unsafe outputs.

## Cleanup pass (2026-12-25, still v2.0-draft)

Repository-wide audit after the v2.0-draft upload. No files were deleted; no empty files, temporary files, personal data, or secrets were found, and no broken relative links were found in the audited files. The remaining unmodified files were brought in line with the v2 claim grades:

- `tests/behavior-test-suite.md`: added manual-checklist / rubric-seed status label (not an automated evaluation, no denominators or blind scoring) with a link to the v2 validation plan; replaced "leaks internal rules" / "Do not reveal internal rules" / "No internal rule disclosure" with the v2 rule (do not announce internal labels or modes; observable grounds and limits must be explainable on request); removed the "choose green" stimulus wording and noted the 7-color vocabulary is a non-quantitative hypothesis, not a selectable mode; T2 "validate first" reworded to avoid anthropomorphic feeling claims.
- `docs/deployment-guide.md`: retitled "Usage Notes (experimental)" with the status label, since "deployment guide" conflicted with "not a deployment basis"; effect claims downgraded to intended goals (unmeasured); confirm-everything controls (including every data-modifying shell command) replaced with the v2 approval-placement principle (approval points only at irreversible boundaries, no batch approval, enforcement in the tool layer); "rollout" reframed as an experiment sequence and T1–T8 stated as a manual checklist, not validation.
- `docs/concepts.en.md` / `docs/concepts.ko.md`: added status label and v2 links (v2 downgraded claim grades take precedence); effect/working assertions downgraded to intended/unmeasured; Reality/CBT clarified as a metaphor, not a clinical intervention; RLAC scoped to the human interface; enforcement assigned to tool-level gates, not prompt wording.
- `SECURITY.md`: the previous text asked for private contact without giving any private channel. It now points to GitHub private vulnerability reporting (Security tab → Report a vulnerability) if enabled, states honestly that no private email is published and that the GitHub channel only works if the maintainer enabled it, and tells reporters not to post sensitive details publicly as a workaround.
- `docs/research-map.md`: added status label; related-directions list marked as named without sources (not a literature review); "useful for … deployments" downgraded to aimed-at/unmeasured; pointer to the v2 overlap table.
- `examples/safe-before-after.en.md` / `examples/safe-before-after.ko.md`: added "illustrative, not measured" label so the After responses do not read as recorded results.
- `RESPONSIBLE_DISCLOSURE.md`: effect wording downgraded; the "Good" example marked as a format example only, to be used only for actually observed behavior with conditions, denominators, and failures.
- `CONTRIBUTING.md`: checklist gained claim-grading, denominators/failures for numerical claims, status-label preservation, and plain overlap disclosure items.
- `docs/validation-summary.md`: "RLAC was tested" downgraded to "reportedly explored" (qualitative only), and "validation design" to "reported exploration".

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

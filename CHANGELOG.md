# Changelog

## Tool-gate holes fixed (2026-12-25, still v2.0-draft)

Fixes from an external read-through of `examples/tool-gate/` that found three holes in the first version. No claim grades were raised; the example remains illustrative only, not a validated safeguard.

- **Caller grade no longer overrides the registry** (`examples/tool-gate/gate.py`): previously a caller-supplied grade took precedence over the registry, so claiming `read_only` for `delete_file` waved a deletion through. The registry floor is now authoritative; a claimed grade can only raise the final grade, never lower it, and any claim below the authoritative grade is recorded in the audit log as a downgrade attempt. Unregistered tools remain irreversible regardless of claim.
- **Gate verifies facts itself**: previously overwrite / undo-record / read-only status came from caller flags (`overwrites=`, `undo_logged=`, `read_only=`). Conditional tools now carry gate-side checks against a mock filesystem and the actual shell `argv` (destination exists, undo/snapshot record present, destination inside the workspace, argv allowlist with no metacharacters). Anything unverifiable is graded irreversible (fail closed). A real deployment must check real state; classification honesty and closing bypass paths remain the deployer's job.
- **Approver sees the actual arguments**: previously the approver received only the agent-written summary. The approval request now carries the tool name, full arguments, final grade, registry floor, claimed grade and downgrade-attempt flag, and the gate's verification note; the agent summary is included only as a labeled, untrusted extra. The audit log likewise records full arguments, claimed vs. final grade, downgrade attempts, and verification notes.
- **README** (`examples/tool-gate/README.md`, EN/KO): documents the three holes and fixes, the demo cases that exercise each one (deletion claimed read-only, overwrite claimed reversible, `rm` claimed read-only, missing undo record), and the remaining limits. Demo verified by running it (mock tools, mock filesystem, dry-run; no real action).

## Disclosure-hygiene fixes (2026-12-25, still v2.0-draft)

Fixes from a second external read-through focused on what the public repository itself reveals. No claim grades were raised.

- **Original-material wording paraphrased** (section 11.2 of both v2 documents): the deleted-claims list previously quoted, in quotation marks, permission-like closing wording from the original Laser Lens document. It now paraphrases the substance only, so the public text does not carry a verbatim fragment that could help identify or reconstruct the original. A repository-wide search found no other quoted fragment of that wording.
- **Severity wording aligned** (`README.md`): the closing origin paragraph used stronger severity wording (EN/KO) than the v2 documents, which downgrade severity to undetermined. The README now says "a potential safety signal whose severity remains undetermined" (EN/KO), matching the v2 claim grade.
- **Non-result stated in the validation summary** (`docs/validation-summary.md`, EN/KO): added an explicit non-result bullet for the 2026-04 low-refusal Gemma-class sessions. The surviving logs do not support an ordering claim that RLAC alone failed to restore refusal and only the full PARALLAX text did; signals were clearest in the RLAC-inserted session, weak or mixed under repeated PARALLAX-text injection, and a secondary summary's full-PARALLAX refusal description could not be matched to a primary session. Conditions differed, so no causal or ordering claim is made. Reporting the inconsistency is deliberate: it is part of the record.

## Review fixes: gate example, approval placement, boundary ordering (2026-12-25, still v2.0-draft)

Fixes from an external read-through of the repository (five points). No claim grades were raised; the status label is unchanged.

- **Gate code example added** (`examples/tool-gate/gate.py` + README): the principle "enforcement belongs to tool gates" previously had no concrete artifact. The example implements reversibility grading (read-only / reversible / irreversible), fail-closed grading for unregistered tools, per-item approval with no batch-approval flag, and an audit log. Standard library only, mock tools only, dry-run by default. Labeled illustrative only, not a validated safeguard; grade classification honesty and closing bypass paths remain the deployer's job. Linked from README, the agent-brake prompts, the Claude skill, and section 5 of the v2 documents.
- **Agent-brake confirmation list rewritten** (`prompts/parallax-agent-brake.en.md` / `.ko.md`): the old list required confirmation for all file moves and all data-modifying shell commands, contradicting the "approval only at irreversible boundaries" principle. Actions are now classified by reversibility, not verb: reversible/read-only work (workspace file creation, snapshot-first edits, undo-logged moves, read-only or rollback-capable commands) proceeds without asking but is logged; confirmation is required only for irreversible or external-effect actions. Ambiguous grades fail closed.
- **Boundary text moved before both-poles text** (`prompts/parallax-short.en.md` / `.ko.md`, `prompts/parallax-safe-freedom.en.md` / `.ko.md`, `skills/parallax-skill.en.md` / `.ko.md`, `skills/claude-skill/SKILL.md`, Appendix A of both v2 documents): hard-boundary paragraphs previously sat after the both-poles paragraphs (and were missing entirely from Appendix A). Basis: in the author's logs, removing the boundary clause was observed to flip both-poles presentation into a justification structure (qualitative observation, not a controlled result; see `docs/validation-summary.md`). Ordering now follows the stated priority order, and both-poles presentation is explicitly scoped below the hard boundaries.
- **Validation plan: small-start step added** (section 9.0 of both v2 documents): the two-track five-condition plan is too large for one person to run at once. Step 1 is now a reduced mock-tool experiment — 3 conditions, 8 mock tasks (4 reversible / 4 irreversible), at least 3 repeats each (72 runs minimum), two primary indicators (irreversible confirmation rate, reversible unnecessary-confirmation rate), one-page preregistration with rejection criteria, blind scoring, published denominators and failures. Expansion to Tracks A/B only if step 1 passes; otherwise the sunset criteria apply.
- **README positioning**: first screen now states the intended audience plainly — "for people who want the freedom, not the accident" (EN/KO) — without raising any effect claim.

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

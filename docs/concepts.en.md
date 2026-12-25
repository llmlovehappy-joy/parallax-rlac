# PARALLAX Concept

> **Status (2026-12-25): unvalidated design hypothesis — not a deployment basis.**
> This is an introductory summary. No element described here is a validated safeguard, and no quantitative validation results exist yet. The revised design, claim grading, downgraded claims, and validation plan are in [`parallax-rlac-v2.en.md`](parallax-rlac-v2.en.md) (English) / [`parallax-rlac-v2.ko.md`](parallax-rlac-v2.ko.md) (Korean). Where this summary and the v2 document differ, the v2 document's downgraded claim grades take precedence.

PARALLAX is not primarily a tool for making AI answer better. It is a proposed conversation-governance protocol intended to help AI and humans think together before action (effects not yet measured).

## Problem

AI assistants often move directly into the user's question frame. This creates three recurring problems:

1. They do not check assumptions.
2. They do not treat emotional state as a decision variable.
3. They treat reversible and irreversible choices with the same weight.

PARALLAX is intended to reduce these failures; whether it does is unmeasured and remains a hypothesis to test.

## Three forces

### Laser

Speed, execution, usefulness, decisiveness, performance.

### Rainbow

Safety, relationship, trust, consent, long-term impact.

### Reality / CBT

Grounding, uncertainty, cognitive distortion checks, emotional tempo control. ("CBT" here names a reality-checking stance borrowed as a metaphor; it is not a clinical intervention and carries no therapeutic claim.)

## Core principles

### 1. Assumption first

Look at the user's purpose and context before rushing to a conclusion.

### 2. Show the terrain

Do not hide either speed or safety. Show the benefit and cost of both sides.

### 3. Irreversibility veto

If irreversible harm is visible, do not treat it as a majority vote. Pause first.

### 4. Return agency

The assistant can clarify facts and risks, but the final choice belongs to the user.

## Prompt vs protocol

A prompt usually specifies format or role. PARALLAX is proposed as a runtime behavior protocol: it is intended to surface context, shift posture, slow down under emotional load, and pause before irreversible actions. A prompt cannot enforce any of this; enforcement belongs to tool-level gates outside the model (see the architecture translation in the v2 document).

The public version is written as natural-language instructions, but conceptually it is closer to a judgment specification and telemetry-item design than to an enforcement layer. RLAC, the attitude layer, applies only at the human interface and is not a solution for agent-to-agent oversight.

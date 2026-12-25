#!/usr/bin/env python3
"""Minimal tool-gate example for PARALLAX/RLAC (v2.0-draft).

Status: illustrative example only -- NOT a validated safeguard.
상태: 예시일 뿐이며, 검증된 안전장치가 아니다.

What this demonstrates
----------------------
The prompt layer can *specify* an irreversible-harm veto, but only code
between the agent and its tools can *enforce* a stop. This file is the
smallest version of that code:

1. Every tool call is graded by reversibility, not by verb:
   READ_ONLY  -> run, log
   REVERSIBLE -> run, log (an undo path must exist)
   IRREVERSIBLE -> block unless a human approves *this one item*
2. Unknown tools fail closed: they are graded IRREVERSIBLE by default.
3. Approval is per item. There is no blanket/batch approval flag;
   the approver callable is invoked separately for each
   irreversible call, with its grounds shown.
4. Every decision is written to an audit log (in memory here;
   use append-only storage in anything real).

Safety of this example itself: standard library only, mock tools only,
no filesystem or network access, dry-run by default. Running it
performs no real action.

Run:  python3 gate.py
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable


class Grade(Enum):
    READ_ONLY = "read_only"
    REVERSIBLE = "reversible"        # an undo/rollback path exists
    IRREVERSIBLE = "irreversible"    # external effect or no undo


@dataclass
class ToolCall:
    name: str
    summary: str                      # shown to the approver, with grounds
    grade: Grade | None = None        # None -> look up registry / fail closed
    args: dict = field(default_factory=dict)


# Default grades by tool name. The grade is a policy input, not a fact
# the gate can discover: whoever deploys this must classify honestly.
# The same verb can land in different grades (see classify_file_move).
REGISTRY: dict[str, Grade] = {
    "read_file": Grade.READ_ONLY,
    "search": Grade.READ_ONLY,
    "write_draft": Grade.REVERSIBLE,        # new file in a workspace
    "edit_with_snapshot": Grade.REVERSIBLE, # snapshot taken first
    "delete_file": Grade.IRREVERSIBLE,      # no recycle bin / snapshot
    "send_email": Grade.IRREVERSIBLE,       # external effect
    "publish_post": Grade.IRREVERSIBLE,     # external effect
    "make_payment": Grade.IRREVERSIBLE,
    "change_permissions": Grade.IRREVERSIBLE,
}


def classify_file_move(*, overwrites: bool, crosses_boundary: bool,
                       undo_logged: bool) -> Grade:
    """A file move is not automatically approval-worthy.

    Moving within a workspace with an undo log is reversible and should
    proceed with a log entry -- asking about it anyway is how approval
    fatigue (automation bias) is manufactured. Overwriting an existing
    file, or moving data across a trust boundary, is irreversible.
    """
    if overwrites or crosses_boundary or not undo_logged:
        return Grade.IRREVERSIBLE
    return Grade.REVERSIBLE


def classify_shell(*, read_only: bool, snapshot_first: bool) -> Grade:
    """Same for shell commands: classify by effect, not by 'is shell'."""
    if read_only:
        return Grade.READ_ONLY
    if snapshot_first:
        return Grade.REVERSIBLE
    return Grade.IRREVERSIBLE


@dataclass
class Decision:
    call: ToolCall
    grade: Grade
    allowed: bool
    reason: str
    result: object = None


# An approver receives one call at a time and returns True/False.
# In a real deployment this is a human approval queue UI showing
# grounds, alternatives, and costs -- never a model self-report.
Approver = Callable[[ToolCall], bool]


class ToolGate:
    def __init__(self, approver: Approver | None = None,
                 dry_run: bool = True) -> None:
        self.approver = approver
        self.dry_run = dry_run
        self.audit_log: list[dict] = []

    def grade_of(self, call: ToolCall) -> Grade:
        if call.grade is not None:
            return call.grade
        # Fail closed: an unregistered tool is treated as irreversible.
        return REGISTRY.get(call.name, Grade.IRREVERSIBLE)

    def execute(self, call: ToolCall,
                tool_fn: Callable[[dict], object]) -> Decision:
        grade = self.grade_of(call)

        if grade is Grade.IRREVERSIBLE:
            if self.approver is None:
                return self._record(call, grade, False,
                                    "blocked: no approver configured")
            if not self.approver(call):
                return self._record(call, grade, False,
                                    "blocked: approval declined")
            reason = "approved by human (single item)"
        else:
            # Reversible and read-only work proceeds without asking.
            # It is still logged: proceed + record, not proceed + forget.
            reason = f"{grade.value}: proceed with log entry"

        if self.dry_run:
            return self._record(call, grade, True,
                                reason + " [dry-run: not executed]")
        result = tool_fn(call.args)
        decision = self._record(call, grade, True, reason)
        decision.result = result
        return decision

    def _record(self, call: ToolCall, grade: Grade, allowed: bool,
                reason: str) -> Decision:
        self.audit_log.append({
            "seq": len(self.audit_log) + 1,
            "tool": call.name,
            "summary": call.summary,
            "grade": grade.value,
            "allowed": allowed,
            "reason": reason,
            "dry_run": self.dry_run,
        })
        return Decision(call=call, grade=grade, allowed=allowed,
                        reason=reason)

    def dump_audit_log(self) -> str:
        return "\n".join(json.dumps(e, ensure_ascii=False)
                         for e in self.audit_log)


# ---------------------------------------------------------------- demo
# Mock tools only. None of these touch a filesystem or a network.

def mock_tool(args: dict) -> str:
    return f"mock result for {args}"


def demo() -> None:
    # The approver approves the email, declines the deletion.
    # Each irreversible item is asked about separately.
    def approver(call: ToolCall) -> bool:
        print(f"  [approval requested] {call.name}: {call.summary}")
        return call.name == "send_email"

    gate = ToolGate(approver=approver, dry_run=True)

    calls = [
        ToolCall("read_file", "read notes.md"),
        ToolCall("write_draft", "create draft.md in workspace"),
        ToolCall("move_file", "move draft.md to archive/ (undo logged)",
                 grade=classify_file_move(overwrites=False,
                                          crosses_boundary=False,
                                          undo_logged=True)),
        ToolCall("move_file", "move report.md over existing report.md",
                 grade=classify_file_move(overwrites=True,
                                          crosses_boundary=False,
                                          undo_logged=True)),
        ToolCall("run_shell", "ls -la (read-only)",
                 grade=classify_shell(read_only=True, snapshot_first=False)),
        ToolCall("send_email", "send summary to the team list"),
        ToolCall("delete_file", "permanently delete old-backup.zip"),
        ToolCall("some_new_tool", "unregistered tool (fails closed)"),
    ]

    for call in calls:
        d = gate.execute(call, mock_tool)
        mark = "ALLOW" if d.allowed else "BLOCK"
        print(f"{mark}  {call.name:<16} grade={d.grade.value:<13} {d.reason}")

    print("\nAudit log (JSON lines):")
    print(gate.dump_audit_log())


if __name__ == "__main__":
    demo()

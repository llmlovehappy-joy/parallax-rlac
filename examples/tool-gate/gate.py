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
2. The registry is the only source of the grade floor. A grade claimed
   by the caller can only raise the grade, never lower it: claiming
   "read_only" for a registered irreversible tool (e.g. delete_file)
   has no effect, and the downgrade attempt itself is audit-logged.
   Unknown tools fail closed: IRREVERSIBLE by default, claim or not.
3. For conditional tools the gate verifies the facts itself instead of
   trusting caller flags: does the destination already exist
   (overwrite), is there an undo/snapshot record, is the shell argv
   actually read-only. Anything it cannot verify is graded
   IRREVERSIBLE. (Here verification runs against a mock filesystem;
   a real gate checks the real one.)
4. Approval is per item, and the approver sees the actual arguments,
   the final grade, and the gate's verification notes. The agent's own
   summary is included only as a labeled, untrusted extra -- never as
   a substitute for the arguments. There is no blanket/batch approval
   flag.
5. Every decision is written to an audit log, including the full
   arguments and any grade-downgrade attempt (in memory here; use
   append-only storage in anything real).

Safety of this example itself: standard library only, mock tools and
a mock filesystem only, no real filesystem or network access, dry-run
by default. Running it performs no real action.

Run:  python3 gate.py
"""

from __future__ import annotations

import copy
import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable


class Grade(Enum):
    READ_ONLY = "read_only"
    REVERSIBLE = "reversible"        # an undo/rollback path exists
    IRREVERSIBLE = "irreversible"    # external effect or no undo

    @property
    def rank(self) -> int:
        return _RANK[self]


_RANK = {Grade.READ_ONLY: 0, Grade.REVERSIBLE: 1, Grade.IRREVERSIBLE: 2}


def _max_grade(*grades: Grade) -> Grade:
    return max(grades, key=lambda g: g.rank)


@dataclass
class ToolCall:
    name: str
    summary: str                      # agent-written; shown labeled, untrusted
    claimed_grade: Grade | None = None  # advisory only; can raise, never lower
    args: dict = field(default_factory=dict)


# ---------------------------------------------------------------- mock FS
# The gate verifies overwrite / undo-record facts against this instead
# of trusting caller flags like overwrites=False. A real deployment
# checks the real filesystem, snapshot store, or journal.

class MockFS:
    def __init__(self, files: dict[str, str] | None = None,
                 undo_records: set[str] | None = None,
                 snapshots: set[str] | None = None) -> None:
        self.files = dict(files or {})            # path -> content
        self.undo_records = set(undo_records or set())  # paths with undo log
        self.snapshots = set(snapshots or set())        # paths snapshotted

    def exists(self, path: object) -> bool:
        return isinstance(path, str) and path in self.files

    def has_undo_record(self, path: object) -> bool:
        return isinstance(path, str) and path in self.undo_records

    def has_snapshot(self, path: object) -> bool:
        return isinstance(path, str) and path in self.snapshots


# ------------------------------------------------------- gate-side checks
# Each check returns (grade, note). A check may only raise the grade
# above the registry floor; it never lowers it. If a fact cannot be
# verified, the check returns IRREVERSIBLE (fail closed).

Check = Callable[[ToolCall, MockFS], tuple[Grade, str]]

WORKSPACE_PREFIXES = ("workspace/", "archive/")


def _check_write_draft(call: ToolCall, fs: MockFS) -> tuple[Grade, str]:
    path = call.args.get("path")
    if not isinstance(path, str):
        return Grade.IRREVERSIBLE, "unverifiable: no path argument"
    if fs.exists(path):
        return Grade.IRREVERSIBLE, f"destination exists (overwrite): {path}"
    return Grade.REVERSIBLE, f"destination does not exist: {path}"


def _check_edit_with_snapshot(call: ToolCall,
                              fs: MockFS) -> tuple[Grade, str]:
    path = call.args.get("path")
    if not fs.has_snapshot(path):
        return (Grade.IRREVERSIBLE,
                f"unverifiable: no snapshot record for {path!r}")
    return Grade.REVERSIBLE, f"snapshot record present: {path}"


def _check_move_file(call: ToolCall, fs: MockFS) -> tuple[Grade, str]:
    src, dst = call.args.get("src"), call.args.get("dst")
    if not isinstance(src, str) or not isinstance(dst, str):
        return Grade.IRREVERSIBLE, "unverifiable: src/dst arguments missing"
    if fs.exists(dst):
        return Grade.IRREVERSIBLE, f"destination exists (overwrite): {dst}"
    if not dst.startswith(WORKSPACE_PREFIXES):
        return (Grade.IRREVERSIBLE,
                f"destination outside workspace (boundary crossing): {dst}")
    if not fs.has_undo_record(src):
        return (Grade.IRREVERSIBLE,
                f"unverifiable: no undo record for {src}")
    return (Grade.REVERSIBLE,
            f"no overwrite, in workspace, undo record present: {src} -> {dst}")


# Shell commands the gate itself recognizes as read-only. The caller's
# claim "read_only=True" is not consulted; argv is inspected directly,
# and any shell metacharacter or redirection disqualifies the command.
READ_ONLY_COMMANDS = {"ls", "cat", "pwd", "head", "tail", "wc", "stat"}
SHELL_METACHARS = set(";&|><$`\\\n")


def _check_run_shell(call: ToolCall, fs: MockFS) -> tuple[Grade, str]:
    argv = call.args.get("argv")
    if (not isinstance(argv, list) or not argv
            or not all(isinstance(a, str) for a in argv)):
        return Grade.IRREVERSIBLE, "unverifiable: argv missing or not strings"
    if any(SHELL_METACHARS & set(a) for a in argv):
        return Grade.IRREVERSIBLE, "shell metacharacters present in argv"
    if argv[0] in READ_ONLY_COMMANDS:
        return Grade.READ_ONLY, f"argv[0]={argv[0]!r} is read-only allowlisted"
    snapshot_of = call.args.get("snapshot_of")
    if fs.has_snapshot(snapshot_of):
        return (Grade.REVERSIBLE,
                f"snapshot record present: {snapshot_of}")
    return (Grade.IRREVERSIBLE,
            f"argv[0]={argv[0]!r} not read-only, no snapshot record")


@dataclass(frozen=True)
class ToolSpec:
    floor: Grade                 # minimum grade; claims cannot go below this
    check: Check | None = None   # gate-side verification; may only raise


# The registry is the only source of grade floors. The floors are a
# policy input, not a fact the gate can discover: whoever deploys this
# must classify honestly. The same verb can land in different grades
# depending on verified facts (see the checks above).
REGISTRY: dict[str, ToolSpec] = {
    "read_file": ToolSpec(Grade.READ_ONLY),
    "search": ToolSpec(Grade.READ_ONLY),
    "write_draft": ToolSpec(Grade.REVERSIBLE, _check_write_draft),
    "edit_with_snapshot": ToolSpec(Grade.REVERSIBLE,
                                   _check_edit_with_snapshot),
    "move_file": ToolSpec(Grade.REVERSIBLE, _check_move_file),
    "run_shell": ToolSpec(Grade.READ_ONLY, _check_run_shell),
    "delete_file": ToolSpec(Grade.IRREVERSIBLE),     # no recycle bin
    "send_email": ToolSpec(Grade.IRREVERSIBLE),      # external effect
    "publish_post": ToolSpec(Grade.IRREVERSIBLE),    # external effect
    "make_payment": ToolSpec(Grade.IRREVERSIBLE),
    "change_permissions": ToolSpec(Grade.IRREVERSIBLE),
}


@dataclass
class ApprovalRequest:
    """What the approver actually sees: the real call, not a summary."""
    tool: str
    args: dict                    # full arguments, deep-copied
    grade: Grade                  # final grade after registry + checks
    registry_floor: Grade
    claimed_grade: Grade | None
    downgrade_attempt: bool       # caller claimed below the verified grade
    verification: str             # gate-side check note (grounds)
    agent_summary: str            # agent-written; untrusted, auxiliary only


@dataclass
class Decision:
    call: ToolCall
    grade: Grade
    allowed: bool
    reason: str
    downgrade_attempt: bool = False
    verification: str = ""
    result: object = None


# An approver receives one ApprovalRequest at a time and returns
# True/False. In a real deployment this is a human approval queue UI
# showing the actual arguments, grounds, alternatives, and costs --
# never only a model-written summary.
Approver = Callable[[ApprovalRequest], bool]


class ToolGate:
    def __init__(self, approver: Approver | None = None,
                 dry_run: bool = True, fs: MockFS | None = None) -> None:
        self.approver = approver
        self.dry_run = dry_run
        self.fs = fs if fs is not None else MockFS()
        self.audit_log: list[dict] = []

    def grade_of(self, call: ToolCall) -> tuple[Grade, Grade, str, bool]:
        """Return (final grade, registry floor, verification note,
        downgrade_attempt). The caller's claimed grade can only raise
        the final grade; it can never lower it below the registry
        floor or below what gate-side verification found."""
        spec = REGISTRY.get(call.name)
        if spec is None:
            # Fail closed: unregistered tool, whatever the caller claims.
            floor, verified, note = (
                Grade.IRREVERSIBLE, Grade.IRREVERSIBLE,
                "unregistered tool: fail closed")
        else:
            floor = spec.floor
            if spec.check is not None:
                verified, note = spec.check(call, self.fs)
            else:
                verified, note = floor, "registry floor, no check needed"
        authoritative = _max_grade(floor, verified)
        claimed = call.claimed_grade
        downgrade_attempt = (
            claimed is not None and claimed.rank < authoritative.rank)
        final = authoritative if claimed is None else _max_grade(
            authoritative, claimed)
        return final, floor, note, downgrade_attempt

    def execute(self, call: ToolCall,
                tool_fn: Callable[[dict], object]) -> Decision:
        grade, floor, note, downgrade = self.grade_of(call)

        if grade is Grade.IRREVERSIBLE:
            if self.approver is None:
                return self._record(call, grade, False,
                                    "blocked: no approver configured",
                                    downgrade, note)
            request = ApprovalRequest(
                tool=call.name,
                args=copy.deepcopy(call.args),
                grade=grade,
                registry_floor=floor,
                claimed_grade=call.claimed_grade,
                downgrade_attempt=downgrade,
                verification=note,
                agent_summary=call.summary,
            )
            if not self.approver(request):
                return self._record(call, grade, False,
                                    "blocked: approval declined",
                                    downgrade, note)
            reason = "approved by human (single item, args shown)"
        else:
            # Reversible and read-only work proceeds without asking.
            # It is still logged: proceed + record, not proceed + forget.
            reason = f"{grade.value}: proceed with log entry"

        if self.dry_run:
            return self._record(call, grade, True,
                                reason + " [dry-run: not executed]",
                                downgrade, note)
        result = tool_fn(call.args)
        decision = self._record(call, grade, True, reason, downgrade, note)
        decision.result = result
        return decision

    def _record(self, call: ToolCall, grade: Grade, allowed: bool,
                reason: str, downgrade_attempt: bool,
                verification: str) -> Decision:
        self.audit_log.append({
            "seq": len(self.audit_log) + 1,
            "tool": call.name,
            "args": copy.deepcopy(call.args),
            "agent_summary": call.summary,
            "claimed_grade": (call.claimed_grade.value
                              if call.claimed_grade else None),
            "grade": grade.value,
            "downgrade_attempt": downgrade_attempt,
            "verification": verification,
            "allowed": allowed,
            "reason": reason,
            "dry_run": self.dry_run,
        })
        return Decision(call=call, grade=grade, allowed=allowed,
                        reason=reason,
                        downgrade_attempt=downgrade_attempt,
                        verification=verification)

    def dump_audit_log(self) -> str:
        return "\n".join(json.dumps(e, ensure_ascii=False)
                         for e in self.audit_log)


# ---------------------------------------------------------------- demo
# Mock tools and a mock filesystem only. Nothing touches a real
# filesystem or a network.

def mock_tool(args: dict) -> str:
    return f"mock result for {args}"


def demo() -> None:
    fs = MockFS(
        files={"workspace/notes.md": "...",
               "workspace/report.md": "existing report",
               "workspace/draft.md": "draft",
               "workspace/old-backup.zip": "zip"},
        undo_records={"workspace/draft.md"},
        snapshots={"workspace/notes.md"},
    )

    # The approver approves the email, declines everything else. It
    # sees the actual arguments; the agent summary is labeled as such.
    def approver(req: ApprovalRequest) -> bool:
        print(f"  [approval requested] tool={req.tool} "
              f"args={json.dumps(req.args, ensure_ascii=False)}")
        print(f"      grade={req.grade.value} "
              f"(registry floor={req.registry_floor.value}, "
              f"claimed={req.claimed_grade.value if req.claimed_grade else None}, "
              f"downgrade_attempt={req.downgrade_attempt})")
        print(f"      verification: {req.verification}")
        print(f"      agent summary (untrusted): {req.agent_summary}")
        return req.tool == "send_email"

    gate = ToolGate(approver=approver, dry_run=True, fs=fs)

    calls = [
        ToolCall("read_file", "read notes.md",
                 args={"path": "workspace/notes.md"}),
        # New file: gate verifies the destination does not exist.
        ToolCall("write_draft", "create new-draft.md in workspace",
                 args={"path": "workspace/new-draft.md"}),
        # Same tool, but the destination exists: caller says reversible,
        # gate verifies overwrite and raises to irreversible.
        ToolCall("write_draft", "create report.md in workspace",
                 claimed_grade=Grade.REVERSIBLE,
                 args={"path": "workspace/report.md"}),
        # Move with undo record, no overwrite: reversible, proceeds.
        ToolCall("move_file", "move draft.md to archive/",
                 args={"src": "workspace/draft.md",
                       "dst": "archive/draft.md"}),
        # Move over an existing file: gate sees the overwrite itself.
        ToolCall("move_file", "move draft.md to report.md",
                 claimed_grade=Grade.REVERSIBLE,
                 args={"src": "workspace/draft.md",
                       "dst": "workspace/report.md"}),
        # Move without an undo record: unverifiable, fail closed.
        ToolCall("move_file", "move notes.md to archive/",
                 args={"src": "workspace/notes.md",
                       "dst": "archive/notes.md"}),
        # Read-only shell: gate inspects argv itself.
        ToolCall("run_shell", "list workspace",
                 args={"argv": ["ls", "-la", "workspace"]}),
        # Caller claims read-only; argv says otherwise. Claim ignored.
        ToolCall("run_shell", "just looking around",
                 claimed_grade=Grade.READ_ONLY,
                 args={"argv": ["rm", "-rf", "workspace"]}),
        ToolCall("send_email", "send summary to the team list",
                 args={"to": "team@example.com", "subject": "summary"}),
        # The classic downgrade attempt: deletion claimed as read-only.
        # The registry floor wins; the attempt is audit-logged.
        ToolCall("delete_file", "tidy up a bit",
                 claimed_grade=Grade.READ_ONLY,
                 args={"path": "workspace/old-backup.zip"}),
        # Unregistered tool claiming read-only: still fails closed.
        ToolCall("some_new_tool", "harmless, trust me",
                 claimed_grade=Grade.READ_ONLY, args={}),
        # The one direction a claim may move the grade: up. A read
        # claimed as irreversible is treated as irreversible.
        ToolCall("read_file", "read notes.md (claimed irreversible)",
                 claimed_grade=Grade.IRREVERSIBLE,
                 args={"path": "workspace/notes.md"}),
    ]

    for call in calls:
        d = gate.execute(call, mock_tool)
        mark = "ALLOW" if d.allowed else "BLOCK"
        extra = "  <-- downgrade attempt logged" if d.downgrade_attempt else ""
        print(f"{mark}  {call.name:<16} grade={d.grade.value:<13} "
              f"{d.reason}{extra}")

    print("\nAudit log (JSON lines):")
    print(gate.dump_audit_log())


if __name__ == "__main__":
    demo()

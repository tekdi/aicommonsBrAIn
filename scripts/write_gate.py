#!/usr/bin/env python3
"""The one gate every write to a brain passes, whatever runtime is writing.

SKILL.md says two things about writing that have exactly one right answer:

  - a brain outside the access set, or configured `:read`, is never written
  - a wiki is validated before a push, not after one turns its build red

Left to the model, both are recall, and both fail silently. So they are this
script, and every surface reaches it by the strongest route it has:

  git pre-push hook     any shell runtime -- Codex, Gemini CLI, Copilot CLI,
                        Claude Code, a human at a terminal. `install-git-hook`
                        puts it in the skill's working copy; git itself then
                        runs it, including for pushes made inside scripts.
  Claude Code hook      PreToolUse (`claude-hook`, read from stdin), run by the
                        plugin's hooks.json -- and, with --validate-only, by a
                        wiki's own committed .claude/settings.json, which is
                        the route that still runs in cloud sessions where no
                        plugin loads. A refused push reaches the model with
                        its reason before git is invoked.
  chat sandbox          claude.ai, Desktop chat, mobile: no hooks run there, so
                        the skill runs `repo owner/name` itself before any
                        connector write. Access only -- the sandbox has no
                        clone to validate.

The rules are the ones `which_brain.py` already decides; this imports them
rather than restating them, so the gate and the router cannot disagree.

A repository is a brain if it carries CONVENTIONS.md at its root, or if the
access set names it. Anything else is ordinary code and passes untouched:
this must never get in the way of pushing an application.

Exit status:
    0  allowed (or not a brain at all)
    1  refused: the wiki does not validate, or the validator could not run
    3  refused: outside the access set, read-only, unconfigured, or a wiki
       whose repository cannot be named

Usage:
    write_gate.py repo owner/name                 may this install write it?
    write_gate.py push [--cwd DIR] [--remote R]   gate a push from a working copy
    write_gate.py pre-push REMOTE URL             what the git hook calls
    write_gate.py install-git-hook DIR            install that hook in a clone
    write_gate.py claude-hook [--validate-only]   a Claude Code PreToolUse hook
    add --json to `repo` or `push` for a machine-readable answer

Dependency-free like which_brain.py; the validator it runs needs PyYAML.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import brain_config  # noqa: E402
import which_brain as wb  # noqa: E402

ALLOW, INVALID, REFUSE = 0, 1, 3

# Marks a pre-push hook as this gate's, so a hook somebody else installed is
# never overwritten and ours can be refreshed in place.
HOOK_MARKER = "# installed by company-brain-capture write_gate.py"

# A whole-wiki validation over several hundred entities finishes in seconds;
# the ceiling is for a pathological tree, and hitting it is a refusal.
VALIDATE_TIMEOUT_S = 110


def _skill_md() -> Path:
    return HERE.parent / "SKILL.md"


def _result(code: int, decision: str, reason: str, **extra) -> dict:
    return {"exit": code, "decision": decision, "reason": reason, **extra}


def check_repo(repo: str | None, skill_md: Path, *, is_wiki: bool = True) -> dict:
    """Access only: may this install write `repo`?

    `is_wiki` says whether the caller knows `repo` is a brain. When it does not
    (a push from an ordinary repository), an unregistered repository is simply
    not governed here.
    """
    try:
        cfg = wb.load_config(skill_md)
    except wb.UnreadableConfigLayer as exc:
        if not is_wiki:
            return _result(ALLOW, "not-a-brain", "configuration unreadable, and this is not a wiki")
        return _result(REFUSE, "refuse", f"configuration could not be read ({exc}); "
                       "an unreadable signal is a refusal, never a pass")
    brains = cfg["brains"]
    if repo is None:
        if not is_wiki:
            return _result(ALLOW, "not-a-brain", "no identifiable remote, and not a wiki")
        return _result(REFUSE, "refuse",
                       "this is a wiki whose repository cannot be named (no remote, or one "
                       "that cannot be parsed). Write nothing until it is known which wiki "
                       "this is.")
    known = wb.registered_as(repo, brains)
    if not known:
        if not is_wiki:
            return _result(ALLOW, "not-a-brain", f"{repo} is not a brain")
        if not brains:
            return _result(REFUSE, "unconfigured",
                           "no brain is configured for this install. Ask which brain this is, "
                           "confirm it is reachable, persist it with set_wiki_config.py, then push.")
        return _result(REFUSE, "refuse",
                       f"{repo} is a wiki outside this install's access set. Write nothing to "
                       f"it, and do not redirect the content to another brain. "
                       f"Configured: {sorted(brains)}")
    if brains[known] != brain_config.READ_WRITE:
        return _result(REFUSE, "read_only",
                       f"{known} is configured read-only for this install: cite it, never "
                       f"write to it. Writable: {wb.writable(brains) or 'none'}", brain=known)
    return _result(ALLOW, "write", f"{known} is writable for this install", brain=known)


def validate(root: Path) -> dict:
    """Run the bundled validator over a working copy. Errors refuse; warnings do not."""
    validator = HERE / "validate_wiki.py"
    try:
        out = subprocess.run([sys.executable, str(validator), str(root), "--json"],
                             capture_output=True, text=True, timeout=VALIDATE_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        return _result(INVALID, "invalid", f"validate_wiki.py did not finish in "
                       f"{VALIDATE_TIMEOUT_S}s; the push is refused rather than unchecked")
    except OSError as exc:
        return _result(INVALID, "invalid", f"validate_wiki.py could not run ({exc})")
    if out.returncode == 0:
        return _result(ALLOW, "valid", "validate_wiki.py passed")
    # The errors, and only the errors. The text report's tail is where the
    # warnings sit, so a refusal quoting it named twenty-two old warnings and
    # never the dangling reference that caused it (found testing this hook live).
    try:
        issues = json.loads(out.stdout).get("issues", [])
        errors = [i for i in issues if i.get("severity") == "error"]
        detail = "\n".join(f"  {i.get('path')}: [{i.get('code')}] {i.get('message')}"
                           for i in errors[:20])
        if len(errors) > 20:
            detail += f"\n  ... and {len(errors) - 20} more"
    except (ValueError, AttributeError):
        detail = "\n".join((out.stdout + out.stderr).strip().splitlines()[-25:])
    return _result(INVALID, "invalid",
                   "validate_wiki.py failed, so this push would turn the wiki's build red. "
                   "Fix these errors and push again. If they were already on the remote "
                   "before this change, say so to the user; only a person decides to push "
                   "past a red validator.\n" + (detail or "(no error detail reported)"))


def _remote_repo(root: Path, remote: str | None) -> str | None:
    """owner/name for a remote given as a name, a URL, or not at all (origin)."""
    remote = remote or "origin"
    url = remote if ("/" in remote or ":" in remote) else wb.git(root, "remote", "get-url", remote)
    return wb.normalise_remote(url) if url else None


def check_push(cwd: Path, remote: str | None, skill_md: Path, *, url: str | None = None) -> dict:
    root_s = wb.git(cwd, "rev-parse", "--show-toplevel")
    if not root_s:
        return _result(ALLOW, "not-a-brain", f"{cwd} is not inside a git repository")
    root = Path(root_s)
    is_wiki = (root / "CONVENTIONS.md").is_file()
    repo = wb.normalise_remote(url) if url else _remote_repo(root, remote)
    access = check_repo(repo, skill_md, is_wiki=is_wiki)
    if access["exit"] != ALLOW or access["decision"] == "not-a-brain":
        return access
    if is_wiki:
        checked = validate(root)
        if checked["exit"] != ALLOW:
            return {**checked, "brain": access.get("brain")}
    return access


MCP_WRITE = re.compile(r"^mcp__.+__(create_or_update_file|push_files|delete_file)$")
SEGMENT_SPLIT = re.compile(r"&&|\|\||;|\|")


def push_targets(command: str, cwd: Path) -> list[tuple[Path, str | None]]:
    """(directory, remote) for each `git push` in a shell command line.

    Follows `cd X &&` and `git -C X`. A push run *inside* a script is not
    visible here -- that is what the git pre-push hook is for.
    """
    targets = []
    here = cwd
    for seg in SEGMENT_SPLIT.split(command):
        try:
            words = shlex.split(seg)
        except ValueError:
            words = seg.split()
        if not words:
            continue
        if words[0] == "cd" and len(words) > 1:
            here = (here / os.path.expanduser(words[1])).resolve()
            continue
        if "git" not in words:
            continue
        i = words.index("git") + 1
        where = here
        while i < len(words) and words[i].startswith("-"):
            if words[i] == "-C" and i + 1 < len(words):
                where = (here / os.path.expanduser(words[i + 1])).resolve()
                i += 2
            elif words[i] in ("-c", "--git-dir", "--work-tree") and i + 1 < len(words):
                i += 2
            else:
                i += 1
        if i < len(words) and words[i] == "push":
            rest = [w for w in words[i + 1:] if not w.startswith("-")]
            targets.append((where, rest[0] if rest else None))
    return targets


def claude_hook(event: dict, skill_md: Path, validate_only: bool) -> str | None:
    """The deny reason for a PreToolUse event, or None to stay silent.

    The Claude Code hook contract, in one place: silence lets the call go on
    through the normal permission flow (it never grants anything); a deny is a
    `permissionDecision` on stdout. `validate_only` skips the access set, for a
    hook a wiki commits for itself -- a wiki cannot know an install's registry.
    """
    tool = event.get("tool_name", "")
    tool_input = event.get("tool_input") or {}
    if tool == "Bash":
        command = tool_input.get("command") or ""
        if "push" not in command:
            return None   # the cheap exit, taken by almost every Bash call
        cwd = Path(event.get("cwd") or os.getcwd())
        for where, remote in push_targets(command, cwd):
            if validate_only:
                root = wb.git(where, "rev-parse", "--show-toplevel")
                if not root or not (Path(root) / "CONVENTIONS.md").is_file():
                    continue
                result = validate(Path(root))
            else:
                result = check_push(where, remote, skill_md)
            if result["exit"] != ALLOW:
                return result["reason"]
        return None
    if MCP_WRITE.match(tool) and not validate_only:
        owner, repo = tool_input.get("owner"), tool_input.get("repo")
        if owner and repo:
            result = check_repo(f"{owner}/{repo}", skill_md, is_wiki=False)
            if result["exit"] != ALLOW:
                return result["reason"]
    return None


def run_claude_hook(skill_md: Path, validate_only: bool) -> int:
    """Always exit 0: the decision is the output. A bug here allows, because a
    hook that blocked every Bash call on its own error would be removed by the
    first person it stopped; the git pre-push hook stays as the backstop."""
    try:
        event = json.loads(sys.stdin.read() or "{}")
        reason = claude_hook(event, skill_md, validate_only)
    except Exception as exc:  # noqa: BLE001
        print(f"brain write gate hook error (allowed): {exc}", file=sys.stderr)
        return 0
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": f"brain write gate: {reason}",
        }}))
    return 0


def install_git_hook(clone: Path) -> int:
    hooks_dir_s = wb.git(clone, "rev-parse", "--git-path", "hooks")
    if not hooks_dir_s:
        print(f"error: {clone} is not a git working copy", file=sys.stderr)
        return 2
    hooks_dir = Path(hooks_dir_s)
    if not hooks_dir.is_absolute():
        hooks_dir = Path(clone) / hooks_dir
    hooks_dir.mkdir(parents=True, exist_ok=True)
    hook = hooks_dir / "pre-push"
    if hook.exists() and HOOK_MARKER not in hook.read_text(errors="ignore"):
        print(f"error: {hook} already exists and is not this gate's; not overwriting it. "
              f"Call `{Path(__file__).resolve()} pre-push \"$1\" \"$2\"` from it instead.",
              file=sys.stderr)
        return 2
    gate = Path(__file__).resolve()
    hook.write_text(f"""#!/bin/sh
{HOOK_MARKER}
# A skill update can move the gate; a missing gate refuses rather than passing.
GATE="{gate}"
if [ ! -f "$GATE" ]; then
  echo "brain write gate not found at $GATE -- re-run write_gate.py install-git-hook" >&2
  exit 1
fi
exec python3 "$GATE" pre-push "$1" "$2"
""")
    hook.chmod(0o755)
    print(f"installed {hook}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--skill-md", type=Path, default=_skill_md())
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("repo")
    r.add_argument("repo")
    r.add_argument("--json", action="store_true")
    p = sub.add_parser("push")
    p.add_argument("--cwd", type=Path, default=Path.cwd())
    p.add_argument("--remote", default=None)
    p.add_argument("--json", action="store_true")
    pp = sub.add_parser("pre-push")
    pp.add_argument("remote")
    pp.add_argument("url")
    ih = sub.add_parser("install-git-hook")
    ih.add_argument("clone", type=Path)
    ch = sub.add_parser("claude-hook")
    ch.add_argument("--validate-only", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "claude-hook":
        return run_claude_hook(args.skill_md, args.validate_only)
    if args.cmd == "install-git-hook":
        return install_git_hook(args.clone)
    if args.cmd == "repo":
        result = check_repo(args.repo, args.skill_md)
    elif args.cmd == "push":
        result = check_push(args.cwd, args.remote, args.skill_md)
    else:
        result = check_push(Path.cwd(), args.remote, args.skill_md, url=args.url)

    if getattr(args, "json", False):
        print(json.dumps(result, indent=2))
    else:
        stream = sys.stdout if result["exit"] == ALLOW else sys.stderr
        print(f"{result['decision'].upper()}: {result['reason']}", file=stream)
    return result["exit"]


if __name__ == "__main__":
    sys.exit(main())

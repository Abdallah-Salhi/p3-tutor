#!/usr/bin/env python3
"""PreToolUse guard: keep keys/ away from the tutor's main conversation.

Reads the hook's JSON from stdin. A call made inside a subagent carries
"agent_type"; only the subagents named in ALLOWED may reach keys/.
Exit 2 blocks the call (the model sees the message on stderr); exit 0 allows it.
Known gaps, accepted: a shell command that builds the name from pieces
(for example `cat k*ys/0001.json`) is not recognised.
"""
import json
import re
import sys

ALLOWED = {"grader", "grade-reviewer"}
MSG = ("Blocked: keys/ holds quiz answer keys, and this conversation may not read them. "
       "Do not look for an answer; for grading, start the grader subagent, and for "
       "tutoring, coach the learner's own reasoning instead.")


def block(why=""):
    sys.stderr.write(MSG + (" (" + why + ")" if why else "") + "\n")
    sys.exit(2)


def norm(p):
    return str(p or "").replace("\\", "/")


def segs(p):
    return [s for s in norm(p).split("/") if s not in ("", ".")]


def touches_keys(p):
    return "keys" in [s.lower() for s in segs(p)]


def is_root(p):
    p = norm(p).strip()
    return p in ("", ".", "./", "/") or p.rstrip("/").endswith(("/.", ))


def main():
    try:
        data = json.load(sys.stdin)
        tool = data.get("tool_name", "")
        args = data.get("tool_input") or {}
        agent = data.get("agent_type")
    except Exception:
        block("the guard could not read its input")
    if agent in ALLOWED:
        sys.exit(0)
    if tool == "Read":
        if touches_keys(args.get("file_path") or args.get("path")):
            block("Read")
    elif tool in ("Grep", "Glob"):
        for k in ("path", "glob", "pattern", "file_path"):
            if touches_keys(args.get(k)):
                block(tool)
        if tool == "Grep" and is_root(args.get("path")):
            block("search a specific folder, not the whole workspace")
    elif tool in ("Bash", "PowerShell"):
        cmd = norm(args.get("command"))
        if re.search(r"(?i)(^|[^a-z0-9_])keys([^a-z0-9_]|$)", cmd):
            block(tool)
        if re.search(r"(?i)(grep\s+-[a-z]*r|rg\b|findstr|select-string|get-childitem\b.*-recurse)", cmd) and \
                re.search(r"(\s\.(\s|$)|\s\*|\s/\s|\*\*)", cmd + " "):
            block("recursive search of the whole workspace")
    sys.exit(0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Blocks a file edit that adds an em dash, which the house style never uses.

Claude Code runs this before Write, Edit, MultiEdit, and NotebookEdit calls, with the call as JSON
on stdin. Exit code 2 blocks the call and shows stderr to Claude, so it can rewrite the text.
"""

import json
import sys

EM_DASH = "—"


def added_text(tool_input):
    """Yields each piece of text the call would write."""
    for key in ("content", "new_string", "new_source"):
        if isinstance(tool_input.get(key), str):
            yield tool_input[key]
    for edit in tool_input.get("edits") or []:
        if isinstance(edit, dict) and isinstance(edit.get("new_string"), str):
            yield edit["new_string"]


def main():
    call = json.load(sys.stdin)
    if any(EM_DASH in text for text in added_text(call.get("tool_input") or {})):
        print(
            "The house style never uses the em dash (U+2014). Use a colon, a period, or "
            "parentheses instead, then try again.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

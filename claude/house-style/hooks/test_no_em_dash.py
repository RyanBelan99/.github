"""Tests for no_em_dash.py, run as a subprocess the way Claude Code runs it."""

import json
import pathlib
import subprocess
import sys
import unittest

HOOK = pathlib.Path(__file__).with_name("no_em_dash.py")
EM_DASH = "—"


def run(tool_name, tool_input):
    """Returns the hook's exit code and stderr for one tool call."""
    call = {"hook_event_name": "PreToolUse", "tool_name": tool_name, "tool_input": tool_input}
    result = subprocess.run(
        [sys.executable, "-I", str(HOOK)],
        input=json.dumps(call),
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode, result.stderr


class NoEmDashTest(unittest.TestCase):

    def test_blocks_a_write_with_an_em_dash(self):
        code, stderr = run("Write", {"file_path": "a.md", "content": f"one {EM_DASH} two"})
        self.assertEqual(code, 2)
        self.assertIn("em dash", stderr)

    def test_blocks_an_edit_that_adds_one(self):
        code, _ = run("Edit", {"old_string": "a", "new_string": f"a{EM_DASH}b"})
        self.assertEqual(code, 2)

    def test_blocks_any_edit_in_a_multi_edit(self):
        edits = [{"old_string": "a", "new_string": "b"}, {"old_string": "c", "new_string": EM_DASH}]
        code, _ = run("MultiEdit", {"edits": edits})
        self.assertEqual(code, 2)

    def test_blocks_a_notebook_cell(self):
        code, _ = run("NotebookEdit", {"new_source": f"# x {EM_DASH} y"})
        self.assertEqual(code, 2)

    def test_allows_an_edit_that_removes_one(self):
        code, _ = run("Edit", {"old_string": f"a {EM_DASH} b", "new_string": "a: b"})
        self.assertEqual(code, 0)

    def test_allows_plain_dashes_and_other_tools(self):
        self.assertEqual(run("Write", {"content": "a - b, c – d"})[0], 0)
        self.assertEqual(run("Bash", {"command": f"echo {EM_DASH}"})[0], 0)


if __name__ == "__main__":
    unittest.main()

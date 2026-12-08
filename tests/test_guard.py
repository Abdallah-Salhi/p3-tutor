import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run(tool, agent=None, **args):
    data = {"tool_name": tool, "tool_input": args}
    if agent:
        data["agent_type"] = agent
        data["agent_id"] = "a1"
    return subprocess.run([sys.executable, str(GUARD)], input=json.dumps(data),
                          capture_output=True, text=True).returncode


class GuardTests(unittest.TestCase):
    def test_main_read_blocked(self):
        for p in ("keys/0001.json", "./keys/0001.json", "keys\\0001.json", "/work/ws/keys/0001.json"):
            self.assertEqual(run("Read", file_path=p), 2, p)

    def test_main_grep_blocked(self):
        self.assertEqual(run("Grep", pattern="answer", path="keys"), 2)
        self.assertEqual(run("Grep", pattern="answer", glob="keys/*.json"), 2)
        self.assertEqual(run("Grep", pattern="answer"), 2)
        self.assertEqual(run("Grep", pattern="answer", path="."), 2)

    def test_main_glob_blocked(self):
        self.assertEqual(run("Glob", pattern="keys/*.json"), 2)

    def test_main_bash_blocked(self):
        self.assertEqual(run("Bash", command="cat keys/0001.json"), 2)
        self.assertEqual(run("Bash", command="ls ./keys"), 2)
        self.assertEqual(run("Bash", command="grep -r answer ."), 2)

    def test_main_powershell_blocked(self):
        self.assertEqual(run("PowerShell", command="Get-Content keys\\0001.json"), 2)

    def test_grader_allowed(self):
        self.assertEqual(run("Read", agent="grader", file_path="keys/0001.json"), 0)
        self.assertEqual(run("Bash", agent="grader", command="cat keys/0001.json"), 0)

    def test_other_subagent_blocked(self):
        self.assertEqual(run("Read", agent="quiz-reviewer", file_path="keys/0001.json"), 2)

    def test_other_reads_allowed(self):
        self.assertEqual(run("Read", file_path="quizzes/0001.json"), 0)
        self.assertEqual(run("Read", file_path="MISSION.md"), 0)
        self.assertEqual(run("Bash", command="ls lessons"), 0)
        self.assertEqual(run("Grep", pattern="agent", path="lessons"), 0)
        self.assertEqual(run("Read", file_path="drafts/0002-key.json"), 0)

    def test_unreadable_input_blocks(self):
        r = subprocess.run([sys.executable, str(GUARD)], input="not json", capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()

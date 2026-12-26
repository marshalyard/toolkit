import subprocess
import sys
import unittest
from pathlib import Path

CHECK = Path(__file__).with_name("check.py")


def passes(title):
    env = {"PR_TITLE": title}
    return subprocess.run([sys.executable, str(CHECK)], env=env, capture_output=True).returncode == 0


class CheckTest(unittest.TestCase):
    def test_accepts_a_typed_title(self):
        for title in ("feat: add a thing", "fix(core): stop it", "docs!: rename", "chore: tidy"):
            with self.subTest(title=title):
                self.assertTrue(passes(title))

    def test_refuses_the_rest(self):
        for title in ("", "Add a thing", "feat:add", "feat: ", "Fix: x"):
            with self.subTest(title=title):
                self.assertFalse(passes(title))

    def test_refuses_when_there_is_no_title(self):
        result = subprocess.run([sys.executable, str(CHECK)], env={}, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("::error", result.stdout)


if __name__ == "__main__":
    unittest.main()

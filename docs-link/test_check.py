import subprocess
import sys
import unittest
from pathlib import Path

CHECK = Path(__file__).with_name("check.py")
LINK = "https://github.com/marshalyard/docs/pull/12"


def passes(body):
    env = {"PR_BODY": body}
    return subprocess.run([sys.executable, str(CHECK)], env=env, capture_output=True).returncode == 0


class CheckTest(unittest.TestCase):
    def test_accepts_a_link(self):
        for body in (LINK, f"Docs: {LINK}", f"[docs]({LINK}).", f"Fix.\r\n\r\nDocs: <{LINK}>\r\n",
                     f"{LINK}/files", "marshalyard/docs#12", "Docs: (marshalyard/docs#12)"):
            with self.subTest(body=body):
                self.assertTrue(passes(body))

    def test_refuses_without_a_link(self):
        for body in ("", "Fixes a bug.", "#12", "docs#12",
                     "https://github.com/marshalyard/docs",
                     "https://github.com/marshalyard/docs/pull/",
                     "https://github.com/marshalyard/docs/issues/12",
                     "https://github.com/marshalyard/pointsman/pull/12",
                     "https://github.com/someone/docs/pull/12",
                     "https://github.com/marshalyard/docs/pull/12abc",
                     f"<!-- {LINK} -->",
                     f"<!--\nDocs: {LINK}\n-->",
                     f"<!-- unclosed {LINK}"):
            with self.subTest(body=body):
                self.assertFalse(passes(body))

    def test_refuses_when_there_is_no_description(self):
        result = subprocess.run([sys.executable, str(CHECK)], env={}, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("::error", result.stdout)


if __name__ == "__main__":
    unittest.main()

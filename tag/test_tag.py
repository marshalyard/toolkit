import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TAG = Path(__file__).with_name("tag.py")


def git(cwd, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
    return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True,
                          text=True).stdout.strip()


class TagTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        root = Path(self.dir.name)
        git(root, "init", "-q", "--bare", "-b", "main", "remote.git")
        self.clone = root / "clone"
        git(root, "clone", "-q", "remote.git", "clone")

    def tearDown(self):
        self.dir.cleanup()

    def merge(self, subject, body=""):
        (self.clone / "f").write_text(subject)
        git(self.clone, "add", "f")
        git(self.clone, "commit", "-q", "-m", subject + (f"\n\n{body}" if body else ""))
        git(self.clone, "push", "-q", "origin", "HEAD:main")

    def run_tag(self):
        env = {**os.environ, "GITHUB_OUTPUT": str(Path(self.dir.name) / "out")}
        subprocess.run([sys.executable, str(TAG)], cwd=self.clone, env=env, check=True)
        return git(self.clone, "tag", "--points-at", "HEAD")

    def test_every_merge_is_tagged_from_the_title(self):
        self.merge("feat: first (#1)")
        self.assertEqual(self.run_tag(), "v0.1.0")
        self.merge("fix: a bug (#2)")
        self.assertEqual(self.run_tag(), "v0.1.1")
        self.merge("feat!: break it (#3)")
        self.assertEqual(self.run_tag(), "v0.2.0")
        self.merge("feat: ready (#4)", "Release-As: 1.0.0")
        self.assertEqual(self.run_tag(), "v1.0.0")
        self.merge("docs: words (#5)")
        self.assertEqual(self.run_tag(), "v1.0.1")

    def test_the_tag_is_pushed(self):
        self.merge("feat: first")
        self.run_tag()
        self.assertEqual(git(self.clone, "ls-remote", "--tags", "origin").split()[-1],
                         "refs/tags/v0.1.0")

    def test_running_again_keeps_the_tag(self):
        self.merge("feat: first")
        self.assertEqual(self.run_tag(), "v0.1.0")
        self.assertEqual(self.run_tag(), "v0.1.0")
        self.assertEqual(git(self.clone, "tag", "--list"), "v0.1.0")


if __name__ == "__main__":
    unittest.main()

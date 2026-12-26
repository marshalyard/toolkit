import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bump import bump, latest, title_ok  # noqa: E402


class BumpTest(unittest.TestCase):
    def test_a_feature_is_a_minor_version(self):
        self.assertEqual(bump((0, 1, 4), "feat: add a thing (#3)"), (0, 2, 0))
        self.assertEqual(bump((1, 2, 3), "feat(api): add a thing"), (1, 3, 0))

    def test_anything_else_is_a_patch(self):
        for title in ("fix: a bug", "docs: words", "chore: tidy", "ci: a job", "something else"):
            with self.subTest(title=title):
                self.assertEqual(bump((1, 2, 3), title), (1, 2, 4))

    def test_a_breaking_change_is_minor_before_one_and_major_after(self):
        for title, body in (("feat!: remove it", ""), ("fix(x)!: remove it (#4)", ""),
                            ("fix: change it", "Why.\n\nBREAKING CHANGE: the flag is gone")):
            with self.subTest(title=title):
                self.assertEqual(bump((0, 3, 1), title, body), (0, 4, 0))
                self.assertEqual(bump((1, 3, 1), title, body), (2, 0, 0))

    def test_a_first_feature_is_0_1_0(self):
        self.assertEqual(bump(latest([]), "feat: first"), (0, 1, 0))

    def test_release_as_sets_the_version(self):
        self.assertEqual(bump((0, 9, 2), "feat: ready", "Release-As: 1.0.0\n"), (1, 0, 0))

    def test_release_as_must_move_forward(self):
        with self.assertRaises(ValueError):
            bump((1, 0, 0), "feat: x", "Release-As: 0.9.0")

    def test_latest_ignores_other_tags_and_compares_numbers(self):
        tags = ["v0.9.0", "v0.10.0", "v0.2.0", "v1.0.0-rc.1", "nightly", "0.99.0"]
        self.assertEqual(latest(tags), (0, 10, 0))

    def test_titles(self):
        for title in ("feat: x", "fix(core): x", "docs!: x", "chore: tidy up"):
            with self.subTest(title=title):
                self.assertTrue(title_ok(title))
        for title in ("", "Add a thing", "feat:x", "Feat: x", "feat: ", "feat(x) add", "wip"):
            with self.subTest(title=title):
                self.assertFalse(title_ok(title))


if __name__ == "__main__":
    unittest.main()

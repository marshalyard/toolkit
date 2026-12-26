"""The next version of a repository, from the title and body of the pull request just merged.

The rule is in ADR 8: a feature is a minor version, a breaking change is a minor version while the
major version is 0 and a major one after, and anything else is a patch.
"""

import re

TITLE = re.compile(r"^(?P<type>[a-z]+)(\([^)]*\))?(?P<breaking>!)?: \S")
BREAKING = re.compile(r"^BREAKING[ -]CHANGE: ", re.MULTILINE)
RELEASE_AS = re.compile(r"^Release-As: (\d+)\.(\d+)\.(\d+)[ \t]*$", re.MULTILINE)
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
# A squash merge adds the pull request's number to the title.
NUMBER = re.compile(r" \(#\d+\)$")


def title_ok(title):
    return TITLE.match(title) is not None


def latest(tags):
    """The highest version among the tags that are plain versions; 0.0.0 when there are none."""
    versions = [tuple(map(int, m.groups())) for t in tags if (m := TAG.match(t))]
    return max(versions, default=(0, 0, 0))


def bump(previous, title, body=""):
    """The version after `previous`, which is a (major, minor, patch) tuple."""
    forced = RELEASE_AS.search(body)
    if forced:
        version = tuple(map(int, forced.groups()))
        if version <= previous:
            raise ValueError(
                f"Release-As: {format_version(version)} is not after {format_version(previous)}"
            )
        return version
    major, minor, patch = previous
    match = TITLE.match(NUMBER.sub("", title))
    breaking = bool(match and match["breaking"]) or bool(BREAKING.search(body))
    if breaking and major > 0:
        return (major + 1, 0, 0)
    if breaking or (match and match["type"] == "feat"):
        return (major, minor + 1, 0)
    return (major, minor, patch + 1)


def format_version(version):
    return ".".join(map(str, version))

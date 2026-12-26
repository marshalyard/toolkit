"""Tags the commit that was just merged with its next version, unless it has one already.

Run in a clone with every tag fetched, on the commit to tag. The title of a squash-merged pull
request is the commit's subject, so the version is worked out from the commit.
"""

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "version"))
from bump import TAG, bump, format_version, latest  # noqa: E402


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def main():
    here = [t for t in git("tag", "--points-at", "HEAD").split() if TAG.match(t)]
    if here:
        # A re-run of the same merge: keep the version it has.
        tag = "v" + format_version(latest(here))
    else:
        version = bump(
            latest(git("tag", "--list").split()),
            git("log", "-1", "--format=%s").strip(),
            git("log", "-1", "--format=%b"),
        )
        tag = "v" + format_version(version)
        git("tag", tag)
        git("push", "origin", f"refs/tags/{tag}")
    print(f"{tag} ({'kept' if here else 'created'})")
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a") as out:
        out.write(f"tag={tag}\nversion={tag[1:]}\n")


if __name__ == "__main__":
    main()

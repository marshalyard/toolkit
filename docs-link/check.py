"""Fails unless the pull request description links to a pull request in marshalyard/docs."""

import os
import re
import sys

# A link in a comment is not shown to readers, so it does not count.
COMMENT = re.compile(r"<!--.*?(-->|$)", re.DOTALL)
LINK = re.compile(
    r"(https://github\.com/marshalyard/docs/pull/|(?<![\w./-])marshalyard/docs#)\d+(?!\w)"
)


def main():
    if LINK.search(COMMENT.sub("", os.environ.get("PR_BODY", ""))):
        return
    print(
        "::error title=No docs pull request::Add a link to a marshalyard/docs pull request "
        "to this pull request's description, such as "
        "https://github.com/marshalyard/docs/pull/<number>. "
        "Editing the description runs this check again."
    )
    sys.exit(1)


if __name__ == "__main__":
    main()

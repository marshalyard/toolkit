"""Fails unless the pull request's title says the kind of change, such as `feat: add a thing`."""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "version"))
from bump import title_ok  # noqa: E402


def main():
    if title_ok(os.environ.get("PR_TITLE", "")):
        return
    print(
        "::error title=Title has no type::Start the title with the kind of change, such as "
        "`feat: add a thing`, `fix: stop it crashing` or `docs: explain it`. The title sets the "
        "next version: `feat` is a minor version, anything else a patch, and a `!` after the type "
        "marks a breaking change. Editing the title runs this check again."
    )
    sys.exit(1)


if __name__ == "__main__":
    main()

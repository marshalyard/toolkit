---
name: change-code
description: Invoke before editing any file in a marshalyard component repository, for any feature, fix or document change, however small. Covers branch, test, checks and the two linked pull requests.
---

# Change code

Every change to a component is two pull requests: the change itself, and an entry in
`marshalyard/docs`. The person you work for decides what is built and what is published.

## 1. Understand

Read `docs/design.md` in the component for the part you are changing; search for it rather than
reading everything. If the change goes against the design or the scope in `README.md`, say so
before writing code. A change to the platform as a whole may need a decision record in
`marshalyard/docs` (`src/adr/`).

## 2. Change

Branch from an up-to-date `main`. For a change in behaviour, write the test first and run it to
see it fail, then write the code. Update `README.md` and
`docs/` in the same branch when behaviour they describe changes.

## 3. Check

Run the checks in the repository's `CLAUDE.md` (or its CI workflow) and read their output. Fix
failures before going on.

## 4. Publish

Show the person the diff summary, commit messages and both descriptions, and wait for their
go-ahead before pushing. Commits and descriptions carry no AI attribution lines. If they cannot
push to a repository, use `gh repo fork`. Without `gh`, give them the text and steps to do it in
the browser.

1. Push the branch and open the component pull request: what changed, why, how it was checked.
   Its title starts with the kind of change (`feat:`, `fix:`, `docs:`, `chore:`; `!` after it for a
   breaking change), because the title sets the version that merging releases.
   Its docs check fails until step 3.
2. In a clone of `marshalyard/docs` (ask where theirs is, or clone into a temporary directory),
   branch from an up-to-date `main` and add an entry at the top of `src/changes/<component>.md`,
   under the introduction:

   ```markdown
   ## YYYY-MM-DD: <title>

   <What changed and why, in a few sentences.> [Pull request](<component pull request URL>)
   ```

   For a component's first entry, create the page with a title and one line of introduction, and
   list it in `src/SUMMARY.md`. Also update the architecture, roadmap or decisions if the change
   affects them. Open the pull request.
3. Add `Docs: <docs pull request URL>` to the component pull request's description, with
   `gh pr edit`. This runs the check again; re-running the old run does not.
4. Watch the checks with `gh pr checks` and report what they say.

Do not merge. When the person does, the component pull request goes first, then the docs one. If
the component pull request is closed, close the docs one too.

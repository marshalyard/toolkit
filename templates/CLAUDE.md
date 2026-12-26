# <component>

<One sentence: what it does.> Its design is in `docs/design.md`; the platform's documents are at
<https://marshalyard.github.io/docs/>.

**Before you edit any file, however small the change, invoke the `marshalyard:change-code` skill.**
If you do not have it, follow the rules below.

## Checks

Run these before every commit:

```sh
<format, lint and test commands, the same as CI>
```

## Rules

- `main` changes only through a pull request. A person approves every merge.
- Each change also has a pull request in `marshalyard/docs` that adds an entry to
  `src/changes/<component>.md`. The two link to each other; the docs one is merged second.
- `README.md` and `docs/` change in the same pull request as the code they describe.
- The pull request title starts with its kind: `feat:`, `fix:`, `docs:` or `chore:`. It sets the
  version, and merging releases it.
- A change in behaviour comes with a test.
- Stay in scope: <where the scope is written>. Ask before adding a dependency.
- No AI attribution lines in commits or pull requests.

## Working

- One task per session. Write decisions into the documents, not only the conversation.
- Search before reading whole files.

# marshalyard toolkit

Helps people who contribute to [marshalyard](https://github.com/marshalyard) with an AI coding
tool. Nobody needs it: the rules are in the [documentation](https://marshalyard.github.io/docs/),
and CI checks what can be checked. The reasons are in the
[toolkit design](https://marshalyard.github.io/docs/design/toolkit.html).

| Part | What it is |
|---|---|
| `marshalyard:change-code` | a Claude Code skill: from a change to its two linked pull requests |
| [`templates/CLAUDE.md`](templates/CLAUDE.md) | the rules every session reads, copied into a component |
| [`docs-link`](docs-link/action.yml) | a CI check for a link to a `marshalyard/docs` pull request |
| [`pr-title`](pr-title/action.yml) | a CI check that the title says the kind of change, such as `feat:` |
| [`tag`](tag/action.yml) | tags a merge with its next version, worked out from the title ([ADR 8](https://marshalyard.github.io/docs/adr/0008-tag-every-merge.html)) |

## Use it in a component

A component repository already set up for it lists the plugin in `.claude/settings.json`. Trust
the folder when Claude Code asks, then install the plugin once for your clone:

```sh
claude plugin install marshalyard@marshalyard --scope project
```

## Add it to a component

1. Copy `templates/CLAUDE.md` to the root and fill in the parts in `<angle brackets>`.
2. Commit `.claude/settings.json`:

   ```json
   {
     "extraKnownMarketplaces": {
       "marshalyard": { "source": { "source": "github", "repo": "marshalyard/toolkit" } }
     },
     "enabledPlugins": { "marshalyard@marshalyard": true },
     "attribution": { "commit": "", "pr": "", "sessionUrl": false }
   }
   ```

3. Add `.github/workflows/docs-link.yml`:

   ```yaml
   name: Docs link

   on:
     pull_request:
       types: [opened, edited, reopened, synchronize]

   permissions: {}

   jobs:
     docs-link:
       name: Docs pull request linked
       runs-on: ubuntu-latest
       steps:
         - uses: marshalyard/toolkit/docs-link@main
   ```

The check reads only the description. It does not open the link, so a reviewer still checks that
the docs pull request is the right one.

4. Add `.github/workflows/pr-title.yml`, the same way, with the `pull_request` types above and
   `uses: marshalyard/toolkit/pr-title@main`. The title sets the version of the next release.
5. Add `.github/workflows/release.yml`, which calls the shared tag workflow in
   `marshalyard/.github` on every push to `main`, and then builds what the repository releases.
   Every merge is tagged and released; nobody tags by hand.

The version rule is in [`version/bump.py`](version/bump.py), once, so that the title check and the
tag cannot disagree.

## Change the toolkit

```sh
python3 docs-link/test_check.py
python3 pr-title/test_check.py
python3 version/test_bump.py
python3 tag/test_tag.py
claude plugin validate .
claude --plugin-dir .   # try it in a session
```

A change merged to `main` reaches every component: the check at once, the plugin when a
contributor updates it.

Every merge to `main` is tagged `vX.Y.Z` from its pull request title, so the title must start with
its kind: `feat:`, `fix:`, `docs:` or `chore:`. Components call the checks at `@main` today; a tag
is there to pin to if a change here ever needs to wait.

## License

MIT or Apache-2.0, at your option.

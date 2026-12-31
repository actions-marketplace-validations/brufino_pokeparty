# Contributing to pokeparty

Thanks for your interest in contributing to **pokeparty**!

## Open an Issue First

**Please open a GitHub Issue before opening a Pull Request.**

Opening an issue first lets us align on scope, design, balance changes, or new features before anyone spends time writing code. PRs without a linked issue may be closed or asked to pause until the approach is discussed.

Good topics for an issue:
- Bug reports (include your workflow config, username/commit count if comfortable, and error output)
- Adding future Pokédex generations (e.g. Gen 3+) or adjusting rarity/evolution thresholds
- SVG layout, accessibility, or theming improvements
- Documentation clarifications

## Local Development

`pokeparty` uses **Python 3.11+ standard library only** (zero external runtime dependencies).

1. Fork the repository and clone it locally:
   ```bash
   git clone https://github.com/<your-username>/pokeparty.git
   cd pokeparty
   ```

2. Create a feature branch referencing your issue:
   ```bash
   git checkout -b issue-<number>-short-description
   ```

3. Run the test suite:
   ```bash
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```

4. Preview a generated SVG locally (offline preview with `--commits` or live with `--username`):
   ```bash
   PYTHONPATH=src python3 -m pokeparty \
     --username <your-github-username> \
     --starter umbreon \
     --output /tmp/party.svg \
     --print-collection
   ```

## Updating the Pokédex

If your change modifies `src/pokeparty/pokedex.py`, regenerate `POKEDEX.md` so documentation stays in sync (enforced by CI):

```bash
PYTHONPATH=src python3 -m pokeparty --export-pokedex POKEDEX.md
```

## Pull Request Checklist

- [ ] Linked to an existing GitHub Issue (`Closes #<number>`)
- [ ] All unit tests pass (`PYTHONPATH=src python3 -m unittest discover -s tests -v`)
- [ ] `POKEDEX.md` regenerated if `src/pokeparty/pokedex.py` changed
- [ ] Zero third-party Python dependencies added unless agreed in the issue
- [ ] Generated SVGs remain valid XML and support both light and dark modes (`prefers-color-scheme: dark`)

## Asset & IP Guidelines

Do not commit copyrighted Pokémon sprite sheets or proprietary Nintendo assets into this repository. `pokeparty` fetches sprites dynamically at generation time from community-maintained open sprite sources (see [LICENSE](LICENSE)).

# pokeparty

Turn your GitHub contributions into an animated 6-Pokémon party — collect Gen 1–2 Pokémon as you commit, evolve them, and field your best 6.

<p align="center">
  <a href="PC_BOX.md">
    <img src="assets/demo.svg" alt="PokéParty example output — click to view full PC Box" width="100%" />
  </a>
</p>

<p align="center"><sub>Click the party card above to browse the full visual <a href="PC_BOX.md">PC Box</a>.</sub></p>

## How It Works

**pokeparty** splits progression into two clean stages, driven deterministically by your GitHub username and rolling 12-month contribution count (zero config file required):

1. **Collect & Evolve (PC Box)**
   - Covers **all 251 Gen 1 & Gen 2 Pokémon** (`#001` Bulbasaur through `#251` Celebi) across 129 evolution families, including all 5 branched families (`Eevee`, `Oddish`, `Poliwag`, `Slowpoke`, `Tyrogue`). See the full [POKEDEX.md](POKEDEX.md) for every species, BST, and evolution threshold.
   - Start with **1 partner** at your first commit, then catch **1 new Pokémon every 25 contributions** (no cap until all 129 families are caught). Catches are deterministic per username — adding commits only grows your collection and never reshuffles previous catches.
   - Crossing evolution thresholds evolves Pokémon you've already caught in place (e.g., `Eevee → Umbreon`, `Charmander → Charmeleon → Charizard`, `Larvitar → Pupitar → Tyranitar`).
   - Higher contribution volumes open rarer encounter pools:

   | Tier | Unlock Pool | Examples |
   |---|---|---|
   | **Common** | `1+` commits | Starters, Eevee, Pikachu, Gastly, Abra, Houndour, Magikarp |
   | **Uncommon** | `250+` commits | Scyther, Heracross, Skarmory, Lapras, Aerodactyl, Snorlax |
   | **Pseudo-Legendary** | `600+` commits | Dratini → Dragonite (`1,450`), Larvitar → Tyranitar (`1,450`) |
   | **Legendary** | `1,600+` commits | Articuno, Zapdos, Moltres, Raikou, Entei, Suicune |
   | **Mythic** | `2,500+` commits | Mewtwo, Lugia, Ho-Oh, Mew, Celebi |

2. **Choose Your Best 6 (Active Party)**
   - **Zero-config default:** Automatically selects your strongest, type-diverse 6 Pokémon from your unlocked collection based on rarity tier and canonical Base Stat Total (BST).
   - **One-click PC Box browsing:** The Action automatically generates a visual sprite gallery in `PC_BOX.md` right alongside `assets/party.svg`. Wrap your SVG in `<a href="PC_BOX.md">` so anyone clicking your party card can immediately browse every Pokémon you've collected — and optionally pin favorites via the `party` input. You can only field Pokémon you've actually earned.

## Quick Start (GitHub Profile README)

1. Add `.github/workflows/pokeparty.yml` to your GitHub profile repository (`<username>/<username>`):

```yaml
name: Update PokéParty

on:
  schedule:
    - cron: "0 6 * * *"
  workflow_dispatch:

permissions:
  contents: write

jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: brufino/pokeparty@main
        with:
          output: assets/party.svg
          collection-output: PC_BOX.md
          # Optional: pick your common starter partner
          # starter: umbreon
          # Optional: hand-pick favorites from your unlocked collection
          # party: umbreon, charizard, gengar

      - name: Commit updated SVG and PC Box
        run: |
          if git diff --quiet assets/party.svg PC_BOX.md; then exit 0; fi
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add assets/party.svg PC_BOX.md
          git commit -m "chore: update PokéParty"
          git push
```

2. Embed the generated SVG in your profile `README.md`, linked directly to `PC_BOX.md`:

```html
<p align="center">
  <a href="PC_BOX.md">
    <img src="assets/party.svg" alt="My PokéParty — click to view full PC Box" width="100%" />
  </a>
</p>
```

The SVG automatically adapts to **GitHub Light & Dark modes** via `@media (prefers-color-scheme: dark)` and embeds sprites directly as self-contained data URIs so it never depends on external runtime servers.

## Action Inputs

| Input | Default | Description |
|---|---|---|
| `username` | Repository owner | GitHub username to fetch 12-month contributions for |
| `output` | `assets/party.svg` | Output SVG file path |
| `collection-output` | `PC_BOX.md` | Visual sprite-illustrated PC Box Markdown page (`""` to disable) |
| `starter` | *(seeded)* | Optional Gen 1–2 common starter partner (e.g. `umbreon`, `charmander`, `gastly`) |
| `party` | *(auto Best 6)* | Optional comma-separated list of unlocked Pokémon to prioritize in your 6 |
| `generations` | `1,2` | Pokédex generations (`1`, `2`, or `1,2`) |
| `animated` | `true` | `true` for animated Gen V pixel GIFs, `false` for lightweight static PNGs |
| `config` | *(none)* | Optional path to a lightweight `pokeparty.yml` file |

## Local CLI Usage

No external Python dependencies required (Python 3.11+ stdlib only):

```bash
PYTHONPATH=src python3 -m pokeparty \
  --username brufino \
  --starter umbreon \
  --output assets/party.svg \
  --print-collection
```

Run tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and **open a GitHub Issue before submitting a Pull Request** so we can align on the approach first.

## Credits & Disclaimer

- Animated and static pixel sprites are sourced from [PokeAPI/sprites](https://github.com/PokeAPI/sprites) (classic Gen V Black/White pixel sprite lineage, as also referenced by [pokencyclopedia.info](https://www.pokencyclopedia.info) and PokéRogue).
- Inspired by [jasonlong/isometric-contributions](https://github.com/jasonlong/isometric-contributions) and [gitpokecol/github-pokemon-collection](https://github.com/gitpokecol/github-pokemon-collection).
- All Pokémon names, characters, and sprites are the intellectual property of **Nintendo / Creatures Inc. / GAME FREAK inc. / The Pokémon Company**. This project is an unofficial, non-commercial fan project released under the [MIT License](LICENSE).

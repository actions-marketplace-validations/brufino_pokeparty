"""CLI entry point for pokeparty (`python -m pokeparty`)."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from .engine import build_party_plan
from .github import fetch_contributions
from .renderer import render_party_svg
from .sprites import SpriteAsset, fetch_sprite
from .summary import render_collection_markdown, render_pokedex_markdown, render_summary_markdown


def _parse_csv(raw: Optional[str]) -> List[str]:
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def _parse_simple_yaml(path: Path) -> Dict[str, str]:
    """Parse a lightweight key: value YAML config file with zero external dependencies."""
    cfg: Dict[str, str] = {}
    current_list_key: Optional[str] = None
    list_items: List[str] = []

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line.lstrip().startswith("- ") and current_list_key:
            list_items.append(line.lstrip()[2:].strip().strip('"').strip("'"))
            cfg[current_list_key] = ",".join(list_items)
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip().lower()
            val = val.strip().strip('"').strip("'")
            if val == "":
                current_list_key = key
                list_items = []
            else:
                current_list_key = None
                if val.startswith("[") and val.endswith("]"):
                    val = ",".join(v.strip().strip('"').strip("'") for v in val[1:-1].split(",") if v.strip())
                cfg[key] = val
    return cfg


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="pokeparty",
        description="Generate an animated 6-Pokémon party SVG from GitHub contributions.",
    )
    parser.add_argument("--username", help="GitHub username (defaults to GITHUB_REPOSITORY_OWNER)")
    parser.add_argument("--output", default="assets/party.svg", help="Output SVG path")
    parser.add_argument("--starter", help="Optional Gen 1–2 common starter partner (e.g. umbreon)")
    parser.add_argument(
        "--party",
        help="Optional comma-separated favorite Pokémon from your collection to prioritize in your 6",
    )
    parser.add_argument("--generations", default="1,2", help="Comma-separated generations (default: 1,2)")
    parser.add_argument("--static", action="store_true", help="Use static PNG sprites instead of animated GIFs")
    parser.add_argument("--commits", type=int, help="Override contribution count (for offline preview/testing)")
    parser.add_argument("--cache-dir", help="Optional local directory to cache downloaded sprites")
    parser.add_argument("--config", help="Optional lightweight YAML config file (e.g. pokeparty.yml)")
    parser.add_argument(
        "--collection-out",
        help="Write a visual sprite-illustrated PC Box Markdown file (e.g. PC_BOX.md)",
    )
    parser.add_argument("--summary-out", help="Write Markdown PC Box & Party summary to this path")
    parser.add_argument("--print-collection", action="store_true", help="Print full PC Box summary to stdout")
    parser.add_argument(
        "--export-pokedex",
        help="Export the complete Pokédex reference Markdown (e.g. POKEDEX.md) and exit",
    )

    args = parser.parse_args(argv)

    if args.export_pokedex:
        out = Path(args.export_pokedex)
        out.write_text(render_pokedex_markdown(), encoding="utf-8")
        print(f"[pokeparty] Exported Pokédex reference -> {out}")
        return 0

    cfg: Dict[str, str] = {}
    if args.config:
        cfg_path = Path(args.config)
        if not cfg_path.exists():
            parser.error(f"Config file not found: {cfg_path}")
        cfg = _parse_simple_yaml(cfg_path)

    username = args.username or cfg.get("username") or os.environ.get("GITHUB_REPOSITORY_OWNER")
    if not username:
        parser.error("--username is required (or set GITHUB_REPOSITORY_OWNER / config username).")

    starter = args.starter or cfg.get("starter") or None
    preferred_party = _parse_csv(args.party or cfg.get("party"))
    gen_raw = args.generations if args.generations != "1,2" else cfg.get("generations", "1,2")
    generations = tuple(int(g) for g in _parse_csv(gen_raw)) or (1, 2)
    animated = not args.static and cfg.get("animated", "true").lower() != "false"
    output_path = Path(args.output if args.output != "assets/party.svg" else cfg.get("output", "assets/party.svg"))
    cache_dir = Path(args.cache_dir) if args.cache_dir else None

    if args.commits is not None:
        total_contributions = max(0, args.commits)
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        stats = fetch_contributions(username, token=token)
        total_contributions = stats.total_contributions

    plan = build_party_plan(
        username=username,
        total_contributions=total_contributions,
        starter=starter,
        preferred_party=preferred_party,
        generations=generations,
    )

    sprites: Dict[int, SpriteAsset] = {}
    for mon in plan.party:
        sprites[mon.species.dex_id] = fetch_sprite(
            mon.species.dex_id,
            animated=animated,
            cache_dir=cache_dir,
        )

    svg = render_party_svg(plan=plan, sprites=sprites)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")

    collection_out_raw = args.collection_out or cfg.get("collection_out")
    if collection_out_raw:
        collection_path = Path(collection_out_raw)
        collection_path.parent.mkdir(parents=True, exist_ok=True)
        collection_path.write_text(render_collection_markdown(plan), encoding="utf-8")

    summary_md = render_summary_markdown(plan)
    summary_target = args.summary_out or os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_target:
        with open(summary_target, "a", encoding="utf-8") as fh:
            fh.write(summary_md)

    if args.print_collection:
        print(summary_md)
    else:
        party_names = ", ".join(m.species.name for m in plan.party)
        print(
            f"[pokeparty] @{username}: {total_contributions:,} contributions -> "
            f"{len(plan.collection)} collected | Party: [{party_names}] -> {output_path}"
        )
        for note in plan.notes:
            print(f"[pokeparty] note: {note}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Generate a clean Markdown PC Box & Party report (ideal for $GITHUB_STEP_SUMMARY)."""

from __future__ import annotations

from typing import Dict, List

from .engine import CATCH_INTERVAL, PartyPlan
from .pokedex import BRANCHED_FAMILIES, LINEAR_LINES, Rarity, all_species
from .sprites import STATIC_SPRITE_URL


def render_pokedex_markdown() -> str:
    """Generate a complete, human-readable POKEDEX.md reference directly from catalog code."""
    species_list = all_species()
    gen1_count = sum(1 for s in species_list if s.gen == 1)
    gen2_count = sum(1 for s in species_list if s.gen == 2)
    total_lines = len(BRANCHED_FAMILIES) + len(LINEAR_LINES)

    # Map each species dex_id -> encounter pool tier so the full index shows unlock requirements
    species_pool: Dict[int, Rarity] = {}
    for fam in BRANCHED_FAMILIES:
        for sp in fam.prefix_stages:
            species_pool[sp.dex_id] = fam.unlock_tier
        for sp in fam.branches.values():
            species_pool[sp.dex_id] = fam.unlock_tier
    for line in LINEAR_LINES:
        for sp in line.stages:
            species_pool[sp.dex_id] = line.unlock_tier

    lines: List[str] = [
        "# PokéParty Pokédex (Gen 1 & Gen 2)",
        "",
        "<!-- Auto-generated from src/pokeparty/pokedex.py via `python3 -m pokeparty --export-pokedex POKEDEX.md` -->",
        "",
        f"Complete reference of all **{len(species_list)} Pokémon** across **{total_lines} evolution families** "
        f"(**Gen 1:** {gen1_count} · **Gen 2:** {gen2_count} · **{len(BRANCHED_FAMILIES)} branched families**).",
        "",
        "## Rarity Tiers & Catch Cadence",
        "",
        f"You start with **1 partner** at your first commit (`1+`), then catch **1 new Pokémon every `{CATCH_INTERVAL}` contributions** "
        f"(with no cap until you've collected all {total_lines} Gen 1–2 families). "
        "Higher 12-month contribution totals open rarer pools, and your first catch past each tier threshold guarantees a Pokémon from that tier:",
        "",
        "| Tier | Pool Unlocks At | Party Power Bonus |",
        "|---|---|---|",
    ]
    for tier in (Rarity.COMMON, Rarity.UNCOMMON, Rarity.PSEUDO, Rarity.LEGENDARY, Rarity.MYTHIC):
        lines.append(f"| **{tier.label}** | `{tier.encounter_min_commits:,}+` commits | `+{tier.tier_bonus}` |")

    lines.extend(
        [
            "",
            "## Branched Evolution Families",
            "",
            "Branched families resolve deterministically from your GitHub username, or follow your explicit `starter` / `party` preference:",
            "",
            "| Family | Pool Tier | Base Path | Branches (Evolution Threshold) |",
            "|---|---|---|---|",
        ]
    )
    for fam in BRANCHED_FAMILIES:
        base_str = " → ".join(
            f"{s.name} (`{s.min_commits:,}`)" if s.min_commits else s.name for s in fam.prefix_stages
        )
        branch_str = " / ".join(
            f"**{sp.name}** (`{sp.min_commits:,}`)" for sp in fam.branches.values()
        )
        lines.append(f"| `{fam.line_id}` | {fam.unlock_tier.label} | {base_str} | {branch_str} |")

    lines.extend(["", "## Evolution Families by Encounter Pool", ""])
    for tier in (Rarity.MYTHIC, Rarity.LEGENDARY, Rarity.PSEUDO, Rarity.UNCOMMON, Rarity.COMMON):
        tier_lines = [l for l in LINEAR_LINES if l.unlock_tier == tier]
        tier_branched = [f for f in BRANCHED_FAMILIES if f.unlock_tier == tier]
        lines.append(
            f"### {tier.label} Pool (`{tier.encounter_min_commits:,}+` commits · "
            f"{len(tier_lines) + len(tier_branched)} families)"
        )
        lines.append("")
        lines.append("| Family | Evolution Chain | Final BST |")
        lines.append("|---|---|---|")
        for fam in tier_branched:
            prefix = " → ".join(s.name for s in fam.prefix_stages)
            branches = " / ".join(f"{s.name} (`{s.min_commits:,}`)" for s in fam.branches.values())
            max_bst = max(s.bst for s in fam.branches.values())
            lines.append(f"| `{fam.line_id}` | {prefix} → {branches} | `{max_bst}` |")
        for line in tier_lines:
            chain = " → ".join(
                f"{s.name} (`{s.min_commits:,}`)" if s.min_commits else s.name for s in line.stages
            )
            lines.append(f"| `{line.line_id}` | {chain} | `{line.stages[-1].bst}` |")
        lines.append("")

    lines.extend(
        [
            "## Full National Pokédex Index (#001–#251)",
            "",
            "| # | Pokémon | Gen | Types | BST | Rarity | Encounter Pool | Evo Threshold |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for sp in species_list:
        pool = species_pool[sp.dex_id]
        evo_str = f"`{sp.min_commits:,}`" if sp.min_commits else "Base"
        lines.append(
            f"| `#{sp.dex_id:03d}` | **{sp.name}** | {sp.gen} | {' / '.join(sp.types)} | "
            f"`{sp.bst}` | {sp.rarity.label} | {pool.label} (`{pool.encounter_min_commits:,}+`) | {evo_str} |"
        )

    return "\n".join(lines) + "\n"


def render_collection_markdown(plan: PartyPlan) -> str:
    """Generate a visual, sprite-illustrated PC Box page (e.g. PC_BOX.md) for easy browsing on GitHub."""
    party_ids = {m.line.line_id for m in plan.party}
    total_families = len(BRANCHED_FAMILIES) + len(LINEAR_LINES)

    lines: List[str] = [
        f"# @{plan.username}'s PokéParty PC Box",
        "",
        f"> **{len(plan.collection)} / {total_families}** Gen 1–2 families collected · "
        f"**{plan.total_contributions:,}** contributions (12m) · "
        f"**{len(plan.party)} / 6** Active Party",
        "",
    ]

    if plan.next_milestone:
        lines.append(
            f"**Next milestone:** {plan.next_milestone.label} (`{plan.next_milestone.remaining:,}` commits to go)"
        )
        lines.append("")

    if plan.notes:
        lines.append("### Notes")
        for note in plan.notes:
            lines.append(f"- {note}")
        lines.append("")

    # --- Visual Active Party (6-across sprite strip) ---
    lines.extend(["## Active Party (Best 6)", ""])
    if plan.party:
        cols = len(plan.party)
        header_cells = [
            f"Slot {i}{' ★' if m.is_starter else ''}" for i, m in enumerate(plan.party, start=1)
        ]
        lines.append("| " + " | ".join(header_cells) + " |")
        lines.append("|" + "|".join([":---:"] * cols) + "|")

        sprite_cells = []
        for mon in plan.party:
            sp = mon.species
            img_url = STATIC_SPRITE_URL.format(dex_id=sp.dex_id)
            evo_note = f"<br/><sub>→ {mon.next_evolution.name} @ {mon.next_evolution.min_commits:,}</sub>" if mon.next_evolution else ""
            sprite_cells.append(
                f'<img src="{img_url}" width="64" alt="{sp.name}" /><br/>'
                f"**{sp.name}**<br/>"
                f"<sub>`#{sp.dex_id:03d}` · {' / '.join(sp.types)}</sub>"
                f"{evo_note}"
            )
        lines.append("| " + " | ".join(sprite_cells) + " |")
        lines.append("")
    else:
        lines.append("_No Pokémon caught yet — make your first commit to unlock your starter!_")
        lines.append("")

    # --- Full PC Box Visual Grid (6 Pokémon per row, sorted by Power Score) ---
    lines.extend([f"## Full PC Box ({len(plan.collection)} Collected)", ""])
    ordered = sorted(plan.collection, key=lambda m: (-m.power_score, m.caught_at))

    if ordered:
        cols = 6
        lines.append("| " + " | ".join([""] * cols) + " |")
        lines.append("|" + "|".join([":---:"] * cols) + "|")
        for start in range(0, len(ordered), cols):
            chunk = ordered[start : start + cols]
            row_cells: List[str] = []
            for mon in chunk:
                sp = mon.species
                img_url = STATIC_SPRITE_URL.format(dex_id=sp.dex_id)
                in_party = " ★" if mon.line.line_id in party_ids else ""
                row_cells.append(
                    f'<img src="{img_url}" width="56" alt="{sp.name}" /><br/>'
                    f"**{sp.name}**{in_party}<br/>"
                    f"<sub>`#{sp.dex_id:03d}` · {sp.rarity.short_label}</sub><br/>"
                    f"<sub>Caught @ {mon.caught_at:,}</sub>"
                )
            while len(row_cells) < cols:
                row_cells.append("")
            lines.append("| " + " | ".join(row_cells) + " |")
        lines.append("")
        lines.append("<sub>`★` indicates a Pokémon currently in your Active Party.</sub>")
        lines.append("")

    # --- Detailed Table (collapsible for clean scanning) ---
    lines.extend(
        [
            "<details>",
            f"<summary>Detailed stats table ({len(ordered)} Pokémon)</summary>",
            "",
            "| # | Pokémon | Types | Rarity | BST | Power | Caught At | Next Evolution | Status |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for mon in ordered:
        sp = mon.species
        status = "**In Party**" if mon.line.line_id in party_ids else "PC Box"
        evo = f"{mon.next_evolution.name} (`{mon.next_evolution.min_commits:,}`)" if mon.next_evolution else "Max"
        lines.append(
            f"| `#{sp.dex_id:03d}` | **{sp.name}** | {' / '.join(sp.types)} | {sp.rarity.label} | "
            f"`{sp.bst}` | `{mon.power_score}` | `{mon.caught_at:,}` | {evo} | {status} |"
        )
    lines.extend(["", "</details>", ""])

    lines.extend(
        [
            "---",
            "<sub>Generated automatically by [pokeparty](https://github.com/brufino/pokeparty). "
            "Sprites from PokeAPI/sprites; Pokémon © Nintendo / Creatures Inc. / GAME FREAK inc. / The Pokémon Company.</sub>",
            "",
        ]
    )
    return "\n".join(lines)


def render_summary_markdown(plan: PartyPlan) -> str:
    lines: List[str] = [
        f"## PokéParty Summary for `@{plan.username}`",
        "",
        f"- **12-Month Contributions:** `{plan.total_contributions:,}`",
        f"- **Collected (PC Box):** `{len(plan.collection)}` Pokémon",
        f"- **Active Party:** `{len(plan.party)} / 6` ({'Custom selection' if plan.custom_party_applied else 'Auto-picked Best 6'})",
    ]
    if plan.next_milestone:
        lines.append(
            f"- **Next Milestone:** {plan.next_milestone.label} (`{plan.next_milestone.remaining:,}` commits remaining)"
        )
    lines.append("")

    if plan.notes:
        lines.append("### Notes")
        for note in plan.notes:
            lines.append(f"- {note}")
        lines.append("")

    lines.append("### Active Party (Top 6)")
    lines.append("| Slot | # | Pokémon | Types | Rarity | Power | Next Evolution |")
    lines.append("|---|---|---|---|---|---|---|")
    party_ids = {m.line.line_id for m in plan.party}
    for idx, mon in enumerate(plan.party, start=1):
        sp = mon.species
        star = " ★" if mon.is_starter else ""
        evo = f"{mon.next_evolution.name} ({mon.next_evolution.min_commits:,})" if mon.next_evolution else "Max"
        lines.append(
            f"| {idx} | `#{sp.dex_id:03d}` | **{sp.name}**{star} | {' / '.join(sp.types)} | "
            f"{sp.rarity.label} | `{mon.power_score}` | {evo} |"
        )
    lines.append("")

    lines.append("### Full Collection (PC Box)")
    lines.append("| # | Pokémon | Types | Rarity | Caught At | Power | Status |")
    lines.append("|---|---|---|---|---|---|---|")
    for mon in sorted(plan.collection, key=lambda m: (-m.power_score, m.caught_at)):
        sp = mon.species
        status = "In Party" if mon.line.line_id in party_ids else "PC Box"
        lines.append(
            f"| `#{sp.dex_id:03d}` | {sp.name} | {' / '.join(sp.types)} | "
            f"{sp.rarity.label} | `{mon.caught_at:,}` | `{mon.power_score}` | {status} |"
        )

    return "\n".join(lines) + "\n"

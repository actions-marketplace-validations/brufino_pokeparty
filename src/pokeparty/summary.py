"""Generate a clean Markdown PC Box & Party report (ideal for $GITHUB_STEP_SUMMARY)."""

from __future__ import annotations

from typing import List

from .engine import PartyPlan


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

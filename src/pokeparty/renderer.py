"""Render a minimalist, GitHub-native Light/Dark SVG showcasing a trainer's Active 6 Party."""

from __future__ import annotations

from html import escape
from typing import Dict, List, Optional, Tuple

from .engine import CATCH_INTERVAL, PARTY_UNLOCK_THRESHOLDS, CollectedPokemon, PartyPlan
from .pokedex import Rarity
from .sprites import SpriteAsset


RARITY_COLORS: Dict[Rarity, str] = {
    Rarity.COMMON: "var(--tier-common)",
    Rarity.UNCOMMON: "var(--tier-uncommon)",
    Rarity.RARE: "var(--tier-rare)",
    Rarity.PSEUDO: "var(--tier-pseudo)",
    Rarity.LEGENDARY: "var(--tier-legendary)",
    Rarity.MYTHIC: "var(--tier-mythic)",
}


def _fit_sprite(
    asset: SpriteAsset,
    max_w: float,
    max_h: float,
    center_x: float,
    baseline_y: float,
) -> Tuple[float, float, float, float]:
    """Scale pixel sprite cleanly without stretching, resting its base on baseline_y."""
    scale = min(max_w / asset.width, max_h / asset.height)
    # Prevent tiny base-stage sprites from blowing up awkwardly while keeping larger ones crisp
    scale = min(scale, 1.35)
    draw_w = asset.width * scale
    draw_h = asset.height * scale
    x = center_x - draw_w / 2.0
    # Static 96x96 PNGs have bottom transparent padding; lift slightly less than tightly cropped GIFs
    bottom_nudge = 8.0 if asset.mime_type == "image/png" else 0.0
    y = baseline_y - draw_h + bottom_nudge
    return x, y, draw_w, draw_h


def _render_card(
    index: int,
    x: float,
    y: float,
    w: float,
    h: float,
    mon: Optional[CollectedPokemon],
    sprite: Optional[SpriteAsset],
    next_slot_unlock: Optional[int],
) -> str:
    clip_id = f"card-clip-{index}"
    cx = x + w / 2.0

    if mon is None:
        hint = f"Unlocks at {next_slot_unlock:,}" if next_slot_unlock else "Empty slot"
        return f"""  <g>
    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" class="card-empty"/>
    <g transform="translate({cx - 11:.1f}, {y + 44:.1f})" opacity="0.32">
      <circle cx="11" cy="11" r="10" fill="none" stroke="var(--text-muted)" stroke-width="1.5"/>
      <line x1="1" y1="11" x2="21" y2="11" stroke="var(--text-muted)" stroke-width="1.5"/>
      <circle cx="11" cy="11" r="3" fill="var(--card-bg)" stroke="var(--text-muted)" stroke-width="1.5"/>
    </g>
    <text x="{cx:.1f}" y="{y + 106:.1f}" text-anchor="middle" class="empty-label">{escape(hint)}</text>
  </g>"""

    sp = mon.species
    accent = RARITY_COLORS[sp.rarity]
    dex_str = f"#{sp.dex_id:03d}"
    type_str = " / ".join(sp.types)

    sprite_svg = ""
    if sprite is not None:
        sx, sy, sw, sh = _fit_sprite(
            asset=sprite,
            max_w=82.0,
            max_h=68.0,
            center_x=cx,
            baseline_y=y + 94.0,
        )
        sprite_svg = (
            f'<image x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" '
            f'xlink:href="{sprite.data_uri}" class="pixel-sprite" preserveAspectRatio="xMidYMid meet"/>'
        )

    starter_badge = (
        f'<text x="{x + w - 18:.1f}" y="{y + 20:.1f}" text-anchor="end" class="starter-tag">★</text>'
        if mon.is_starter
        else ""
    )

    return f"""  <g>
    <defs>
      <clipPath id="{clip_id}">
        <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12"/>
      </clipPath>
    </defs>
    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" class="card"/>
    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="2.5" fill="{accent}" clip-path="url(#{clip_id})" opacity="0.88"/>
    <text x="{x + 11:.1f}" y="{y + 20:.1f}" class="dex-num">{dex_str}</text>
    {starter_badge}
    <circle cx="{x + w - 12:.1f}" cy="{y + 16.5:.1f}" r="3" fill="{accent}"/>
    <ellipse cx="{cx:.1f}" cy="{y + 94.5:.1f}" rx="24" ry="4.5" class="sprite-shadow"/>
    {sprite_svg}
    <text x="{cx:.1f}" y="{y + 112:.1f}" text-anchor="middle" class="mon-name">{escape(sp.name)}</text>
    <text x="{cx:.1f}" y="{y + 125:.1f}" text-anchor="middle" class="mon-meta">{escape(type_str)}</text>
  </g>"""


def render_party_svg(
    plan: PartyPlan,
    sprites: Dict[int, SpriteAsset],
) -> str:
    """Render a 900x206 self-contained SVG showing the active 6-Pokémon party and progression."""
    width = 900
    height = 206

    card_count = 6
    gap = 12.0
    card_w = (width - gap * (card_count - 1)) / card_count  # 140.0 exact
    card_h = 136.0
    card_y = 32.0

    # Compute empty-slot unlock hints if trainer has < 6 Pokémon
    locked_thresholds = [m for m in PARTY_UNLOCK_THRESHOLDS if m > plan.total_contributions]

    cards: List[str] = []
    empty_idx = 0
    for i in range(card_count):
        cx = i * (card_w + gap)
        if i < len(plan.party):
            mon = plan.party[i]
            cards.append(
                _render_card(
                    index=i,
                    x=cx,
                    y=card_y,
                    w=card_w,
                    h=card_h,
                    mon=mon,
                    sprite=sprites.get(mon.species.dex_id),
                    next_slot_unlock=None,
                )
            )
        else:
            unlock_hint = locked_thresholds[empty_idx] if empty_idx < len(locked_thresholds) else None
            empty_idx += 1
            cards.append(
                _render_card(
                    index=i,
                    x=cx,
                    y=card_y,
                    w=card_w,
                    h=card_h,
                    mon=None,
                    sprite=None,
                    next_slot_unlock=unlock_hint,
                )
            )

    # Progress bar toward next milestone (catch or evolution)
    if plan.next_milestone is not None:
        ms = plan.next_milestone
        if ms.kind == "catch":
            floor_c = 0 if ms.target_commits == 1 else max(0, ms.target_commits - CATCH_INTERVAL)
        else:
            floor_c = (plan.total_contributions // CATCH_INTERVAL) * CATCH_INTERVAL
        span = max(1, ms.target_commits - floor_c)
        pct = max(0.05, min(0.98, (plan.total_contributions - floor_c) / span))
        progress_w = round(width * pct, 1)
        left_footer = f"Next milestone: {ms.label}"
        right_footer = f"{ms.remaining:,} commits to go"
    else:
        progress_w = float(width)
        left_footer = "All Gen 1–2 milestones unlocked"
        right_footer = "Master Tier"

    collected_n = len(plan.collection)
    party_n = len(plan.party)
    party_mode = "Custom 6" if plan.custom_party_applied else "Best 6"
    header_sub = f"{party_mode} · {collected_n} collected ↗"

    return f"""<svg fill="none" viewBox="0 0 {width} {height}" width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <title>{escape(plan.username)}'s PokéParty — {party_n} Active Pokémon ({collected_n} Collected)</title>
  <style>
    :root {{
      --card-bg: #f6f8fa;
      --card-border: #d0d7de;
      --text-strong: #1f2328;
      --text-muted: #656d76;
      --track-bg: #eaeef2;
      --track-fill: #2da44e;
      --shadow: rgba(31, 35, 40, 0.12);
      --tier-common: #8b949e;
      --tier-uncommon: #2da44e;
      --tier-rare: #0969da;
      --tier-pseudo: #8250df;
      --tier-legendary: #bf8700;
      --tier-mythic: #d4a72c;
    }}

    @media (prefers-color-scheme: dark) {{
      :root {{
        --card-bg: #161b22;
        --card-border: rgba(240, 246, 252, 0.09);
        --text-strong: #e6edf3;
        --text-muted: #8b949e;
        --track-bg: #21262d;
        --track-fill: #3fb950;
        --shadow: rgba(0, 0, 0, 0.42);
        --tier-common: #6e7681;
        --tier-uncommon: #3fb950;
        --tier-rare: #58a6ff;
        --tier-pseudo: #a371f7;
        --tier-legendary: #f2cc60;
        --tier-mythic: #ffd76e;
      }}
    }}

    text {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
    }}

    .header-title {{
      font-size: 13px;
      font-weight: 600;
      fill: var(--text-strong);
    }}

    .header-sub {{
      font-size: 11.5px;
      font-weight: 400;
      fill: var(--text-muted);
    }}

    .card {{
      fill: var(--card-bg);
      stroke: var(--card-border);
      stroke-width: 1;
    }}

    .card-empty {{
      fill: transparent;
      stroke: var(--card-border);
      stroke-width: 1;
      stroke-dasharray: 4 3;
    }}

    .dex-num {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      font-size: 9.5px;
      fill: var(--text-muted);
      opacity: 0.85;
    }}

    .starter-tag {{
      font-size: 9.5px;
      fill: var(--tier-legendary);
    }}

    .sprite-shadow {{
      fill: var(--shadow);
    }}

    .pixel-sprite {{
      image-rendering: pixelated;
      image-rendering: crisp-edges;
    }}

    .mon-name {{
      font-size: 12px;
      font-weight: 600;
      fill: var(--text-strong);
      letter-spacing: -0.01em;
    }}

    .mon-meta {{
      font-size: 9.5px;
      font-weight: 400;
      fill: var(--text-muted);
    }}

    .empty-label {{
      font-size: 10px;
      fill: var(--text-muted);
    }}

    .footer-text {{
      font-size: 11px;
      fill: var(--text-muted);
    }}

    .track {{
      fill: var(--track-bg);
    }}

    .track-fill {{
      fill: var(--track-fill);
    }}
  </style>

  <!-- Header -->
  <g transform="translate(0, 4)">
    <circle cx="7" cy="9" r="6" fill="none" stroke="var(--text-muted)" stroke-width="1.4"/>
    <line x1="1" y1="9" x2="13" y2="9" stroke="var(--text-muted)" stroke-width="1.4"/>
    <circle cx="7" cy="9" r="2" fill="var(--card-bg)" stroke="var(--text-muted)" stroke-width="1.3"/>
    <text x="20" y="13" class="header-title">PokéParty</text>
    <text x="90" y="13" class="header-sub">{escape(header_sub)}</text>
    <text x="{width}" y="13" text-anchor="end" class="header-sub">{plan.total_contributions:,} contributions (12m)</text>
  </g>

  <!-- 6-Pokémon Party Cards -->
{chr(10).join(cards)}

  <!-- Milestone Footer & Progress Track -->
  <g transform="translate(0, 184)">
    <text x="0" y="0" class="footer-text">{escape(left_footer)}</text>
    <text x="{width}" y="0" text-anchor="end" class="footer-text">{escape(right_footer)}</text>
    <rect x="0" y="9" width="{width}" height="3.5" rx="1.75" class="track"/>
    <rect x="0" y="9" width="{progress_w:.1f}" height="3.5" rx="1.75" class="track-fill"/>
  </g>
</svg>
"""

"""Collecting, evolution, and Best-6 party selection engine."""

from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

from .pokedex import (
    BRANCHED_FAMILIES,
    EvolutionLine,
    Rarity,
    Species,
    build_catalog,
    find_line_by_query,
    normalize_slug,
)

# Catch cadence: 1 starter at your first commit, then +1 new Pokémon every 25 contributions
# with no cap until all evolution families in the selected generations are collected.
CATCH_INTERVAL: int = 25

# Backwards-compatible alias for the first 6 party-slot unlock thresholds.
PARTY_UNLOCK_THRESHOLDS: Tuple[int, ...] = (1, 25, 50, 75, 100, 125)

# First catch at or above each threshold guarantees a Pokémon from that newly unlocked rarity tier.
GUARANTEED_TIER_THRESHOLDS: Tuple[Tuple[int, Rarity], ...] = (
    (250, Rarity.UNCOMMON),
    (600, Rarity.PSEUDO),
    (1600, Rarity.LEGENDARY),
    (2500, Rarity.MYTHIC),
)


def catch_threshold_for_slot(index: int) -> int:
    """Return the contribution count required for the Nth catch (0-indexed)."""
    return 1 if index == 0 else index * CATCH_INTERVAL


def catch_milestones_for_commits(commits: int, max_families: int) -> List[int]:
    """Return all catch commit thresholds unlocked at `commits`, capped only by catalog size."""
    if commits < 1 or max_families <= 0:
        return []
    count = min(max_families, 1 + (commits // CATCH_INTERVAL))
    return [catch_threshold_for_slot(i) for i in range(count)]


def next_catch_threshold(commits: int, caught_count: int, max_families: int) -> Optional[int]:
    """Return the next contribution count that triggers a new catch, or None if catalog is complete."""
    if caught_count >= max_families:
        return None
    if commits < 1:
        return 1
    return ((commits // CATCH_INTERVAL) + 1) * CATCH_INTERVAL


@dataclass(frozen=True)
class CollectedPokemon:
    line: EvolutionLine
    species: Species
    caught_at: int
    next_evolution: Optional[Species]
    is_starter: bool = False

    @property
    def power_score(self) -> int:
        starter_bonus = 25 if self.is_starter else 0
        return self.species.rarity.tier_bonus + self.species.bst + starter_bonus


@dataclass(frozen=True)
class NextMilestone:
    kind: str  # "encounter" | "evolution"
    target_commits: int
    prev_commits: int
    label: str

    @property
    def remaining(self) -> int:
        return max(0, self.target_commits - self.prev_commits)


@dataclass(frozen=True)
class PartyPlan:
    username: str
    total_contributions: int
    collection: Tuple[CollectedPokemon, ...]
    party: Tuple[CollectedPokemon, ...]
    next_milestone: Optional[NextMilestone]
    notes: Tuple[str, ...]
    custom_party_applied: bool


def _seeded_rng(username: str) -> random.Random:
    digest = hashlib.sha256(f"pokeparty:v1:{username.strip().lower()}".encode("utf-8")).digest()
    seed = int.from_bytes(digest[:8], "big")
    return random.Random(seed)


def _resolve_branch_choices(
    rng: random.Random,
    starter: Optional[str],
    preferred_party: Sequence[str],
    generations: Sequence[int],
) -> Dict[str, str]:
    """Resolve all branched Gen 1–2 evolution families deterministically or via user preference."""
    gen_set = set(generations)
    candidates = [normalize_slug(raw) for raw in (([starter] if starter else []) + list(preferred_party)) if raw]
    choices: Dict[str, str] = {}
    for fam in BRANCHED_FAMILIES:
        valid_branches = [k for k, sp in sorted(fam.branches.items()) if sp.gen in gen_set]
        if not valid_branches:
            continue
        picked = next((c for c in candidates if c in valid_branches), None)
        choices[fam.line_id] = picked if picked is not None else rng.choice(valid_branches)
    return choices


def _tier_pool_weights(commits: int) -> Dict[Rarity, float]:
    weights: Dict[Rarity, float] = {Rarity.COMMON: 1.0}
    if commits >= Rarity.UNCOMMON.encounter_min_commits:
        weights[Rarity.UNCOMMON] = 1.6
    if commits >= Rarity.PSEUDO.encounter_min_commits:
        weights[Rarity.PSEUDO] = 1.8
    if commits >= Rarity.LEGENDARY.encounter_min_commits:
        weights[Rarity.LEGENDARY] = 2.0
    if commits >= Rarity.MYTHIC.encounter_min_commits:
        weights[Rarity.MYTHIC] = 2.2
    return weights


def build_party_plan(
    username: str,
    total_contributions: int,
    starter: Optional[str] = None,
    preferred_party: Sequence[str] = (),
    generations: Sequence[int] = (1, 2),
    party_size: int = 6,
) -> PartyPlan:
    """
    Two-stage progression engine:
      1. Collect: Deterministically catch & evolve Pokémon from Gen 1–2 as commits grow.
      2. Choose Best 6: Automatically pick the strongest type-diverse 6 from the collection,
         or honor optional user picks validated against actually collected Pokémon.
    """
    commits = max(0, int(total_contributions))
    rng = _seeded_rng(username)
    branch_choices = _resolve_branch_choices(rng, starter, preferred_party, generations)
    catalog = build_catalog(branch_choices=branch_choices, generations=generations)

    # Pre-shuffle each rarity bucket deterministically so adding commits ONLY appends new catches
    # and never reshuffles previously collected Pokémon.
    by_tier: Dict[Rarity, List[EvolutionLine]] = {r: [] for r in Rarity}
    for line in catalog:
        by_tier[line.unlock_tier].append(line)
    for tier in Rarity:
        rng.shuffle(by_tier[tier])

    caught_ids: set[str] = set()
    collected: List[CollectedPokemon] = []
    notes: List[str] = []

    def pop_from_tier(tier: Rarity) -> Optional[EvolutionLine]:
        bucket = by_tier[tier]
        while bucket:
            cand = bucket.pop(0)
            if cand.line_id not in caught_ids:
                return cand
        return None

    # Resolve optional starter override (Encounter #1)
    starter_line: Optional[EvolutionLine] = None
    if starter:
        found = find_line_by_query(catalog, starter)
        if found is None:
            notes.append(f"Starter '{starter}' was not found in Gen {list(generations)}; using seeded starter.")
        elif found.unlock_tier.encounter_min_commits > 0:
            notes.append(
                f"Starter '{starter}' is {found.unlock_tier.label} (unlocks at {found.unlock_tier.encounter_min_commits:,}+ commits); using seeded common starter."
            )
        else:
            starter_line = found

    guaranteed_triggered: set[Rarity] = set()
    milestones = catch_milestones_for_commits(commits, len(catalog))

    for idx, milestone in enumerate(milestones):
        chosen: Optional[EvolutionLine] = None
        if idx == 0 and starter_line is not None:
            chosen = starter_line
        else:
            # Guarantee first catch of a newly unlocked higher rarity tier
            for req_commits, g_tier in GUARANTEED_TIER_THRESHOLDS:
                if milestone >= req_commits and g_tier not in guaranteed_triggered:
                    cand = pop_from_tier(g_tier)
                    if cand is not None:
                        chosen = cand
                        guaranteed_triggered.add(g_tier)
                        break

        if chosen is None:
            # Deterministic weighted draw across currently unlocked non-empty rarity tiers
            weights = _tier_pool_weights(milestone)
            available_tiers = [t for t in weights if any(l.line_id not in caught_ids for l in by_tier[t])]
            if not available_tiers:
                break
            tier_weights = [weights[t] for t in available_tiers]
            picked_tier = rng.choices(available_tiers, weights=tier_weights, k=1)[0]
            chosen = pop_from_tier(picked_tier)

        if chosen is None:
            break

        caught_ids.add(chosen.line_id)
        current_species = chosen.stage_for_commits(commits)
        next_evo = chosen.next_evolution(commits)
        collected.append(
            CollectedPokemon(
                line=chosen,
                species=current_species,
                caught_at=milestone,
                next_evolution=next_evo,
                is_starter=(idx == 0),
            )
        )

    # --- Stage 2: Choose Best 6 (with optional validated user picks) ---
    chosen_party: List[CollectedPokemon] = []
    chosen_line_ids: set[str] = set()
    custom_applied = False

    if preferred_party:
        for raw_pick in preferred_party:
            if len(chosen_party) >= party_size:
                break
            q = normalize_slug(raw_pick)
            if not q:
                continue
            matched: Optional[CollectedPokemon] = None
            for mon in collected:
                if mon.line.line_id == q or mon.species.slug == q or normalize_slug(mon.species.name) == q:
                    matched = mon
                    break
                if any(s.slug == q or normalize_slug(s.name) == q for s in mon.line.stages):
                    matched = mon
                    if mon.species.slug != q:
                        req = next((s.min_commits for s in mon.line.stages if s.slug == q), None)
                        if req and commits < req:
                            notes.append(
                                f"'{raw_pick}' hasn't evolved yet — fielding {mon.species.name} ({req:,} commits to evolve)."
                            )
                    break
            if matched is None:
                notes.append(f"'{raw_pick}' is not in your collection yet — auto-filling slot from your Best 6.")
                continue
            if matched.line.line_id not in chosen_line_ids:
                chosen_party.append(matched)
                chosen_line_ids.add(matched.line.line_id)
                custom_applied = True

    # Auto-pick remaining slots from the strongest type-diverse Pokémon in the collection
    remaining_pool = [m for m in collected if m.line.line_id not in chosen_line_ids]
    used_types: set[str] = {t for m in chosen_party for t in m.species.types}

    while len(chosen_party) < party_size and remaining_pool:
        def effective_score(mon: CollectedPokemon) -> Tuple[int, int, int]:
            novel_types = sum(1 for t in mon.species.types if t not in used_types)
            diversity_bonus = novel_types * 28
            return (mon.power_score + diversity_bonus, mon.species.bst, -mon.caught_at)

        best = max(remaining_pool, key=effective_score)
        chosen_party.append(best)
        chosen_line_ids.add(best.line.line_id)
        used_types.update(best.species.types)
        remaining_pool.remove(best)

    # Sort auto-picked party so starter leads when present, else strongest-first
    if not custom_applied:
        chosen_party.sort(
            key=lambda m: (0 if m.is_starter else 1, -m.species.rarity.rank, -m.species.bst, m.caught_at)
        )

    # --- Compute next upcoming milestone (closest catch OR evolution) ---
    upcoming: List[NextMilestone] = []

    next_catch = next_catch_threshold(commits, len(collected), len(catalog))
    if next_catch is not None:
        tier_hint = "New catch"
        for req_commits, g_tier in GUARANTEED_TIER_THRESHOLDS:
            if next_catch >= req_commits and g_tier not in guaranteed_triggered:
                tier_hint = f"{g_tier.label} catch"
                break
        upcoming.append(
            NextMilestone(
                kind="catch",
                target_commits=next_catch,
                prev_commits=commits,
                label=f"{tier_hint} at {next_catch:,}",
            )
        )

    for mon in collected:
        if mon.next_evolution is not None:
            evo = mon.next_evolution
            upcoming.append(
                NextMilestone(
                    kind="evolution",
                    target_commits=evo.min_commits,
                    prev_commits=commits,
                    label=f"{mon.species.name} → {evo.name} at {evo.min_commits:,}",
                )
            )

    next_milestone = min(upcoming, key=lambda x: x.target_commits) if upcoming else None

    return PartyPlan(
        username=username,
        total_contributions=commits,
        collection=tuple(collected),
        party=tuple(chosen_party),
        next_milestone=next_milestone,
        notes=tuple(notes),
        custom_party_applied=custom_applied,
    )

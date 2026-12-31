"""Tests for deterministic collecting, evolution, and Best-6 party selection."""

import unittest

from pokeparty.engine import ENCOUNTER_MILESTONES, build_party_plan
from pokeparty.pokedex import Rarity


class TestEngine(unittest.TestCase):
    def test_deterministic_for_same_user(self) -> None:
        p1 = build_party_plan("brufino", 1322, starter="umbreon")
        p2 = build_party_plan("brufino", 1322, starter="umbreon")
        self.assertEqual([m.species.dex_id for m in p1.collection], [m.species.dex_id for m in p2.collection])
        self.assertEqual([m.species.dex_id for m in p1.party], [m.species.dex_id for m in p2.party])

    def test_collection_is_monotonic_as_commits_grow(self) -> None:
        low = build_party_plan("brufino", 400, starter="umbreon")
        high = build_party_plan("brufino", 1600, starter="umbreon")

        low_lines = [m.line.line_id for m in low.collection]
        high_lines = [m.line.line_id for m in high.collection]

        # Every previously caught evolution line remains in the collection in the exact same catch order
        self.assertEqual(high_lines[: len(low_lines)], low_lines)
        self.assertGreater(len(high.collection), len(low.collection))

    def test_evolution_triggers_at_threshold(self) -> None:
        early = build_party_plan("brufino", 50, starter="umbreon")
        evolved = build_party_plan("brufino", 300, starter="umbreon")

        self.assertEqual(early.collection[0].species.slug, "eevee")
        self.assertEqual(evolved.collection[0].species.slug, "umbreon")

    def test_high_commits_unlock_rare_tiers(self) -> None:
        plan_pseudo = build_party_plan("brufino", 900)
        self.assertTrue(any(m.line.unlock_tier == Rarity.PSEUDO for m in plan_pseudo.collection))

        plan_leg = build_party_plan("brufino", 1600)
        self.assertTrue(any(m.line.unlock_tier == Rarity.LEGENDARY for m in plan_leg.collection))

        plan_mythic = build_party_plan("brufino", 2500)
        self.assertTrue(any(m.line.unlock_tier == Rarity.MYTHIC for m in plan_mythic.collection))

    def test_zero_commits_produces_empty_collection_with_first_milestone(self) -> None:
        plan = build_party_plan("newuser", 0)
        self.assertEqual(len(plan.collection), 0)
        self.assertEqual(len(plan.party), 0)
        self.assertIsNotNone(plan.next_milestone)
        assert plan.next_milestone is not None
        self.assertEqual(plan.next_milestone.target_commits, ENCOUNTER_MILESTONES[0])

    def test_custom_party_rejects_uncollected_species(self) -> None:
        plan = build_party_plan("brufino", 600, starter="umbreon", preferred_party=("mewtwo", "umbreon"))
        party_slugs = [m.species.slug for m in plan.party]
        self.assertIn("umbreon", party_slugs)
        self.assertNotIn("mewtwo", party_slugs)
        self.assertTrue(any("mewtwo" in n.lower() for n in plan.notes))
        self.assertEqual(len(plan.party), 6)

    def test_starter_cannot_cheat_legendary(self) -> None:
        plan = build_party_plan("brufino", 20, starter="lugia")
        self.assertNotEqual(plan.collection[0].species.slug, "lugia")
        self.assertTrue(any("lugia" in n.lower() for n in plan.notes))


if __name__ == "__main__":
    unittest.main()

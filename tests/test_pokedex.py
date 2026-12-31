"""Tests for the Gen 1–2 Pokédex catalog integrity."""

import unittest

from pokeparty.pokedex import EEVEELUTIONS, Rarity, catalog_for_eevee, find_line_by_query


class TestPokedex(unittest.TestCase):
    def test_all_dex_ids_within_gen1_gen2(self) -> None:
        lines = catalog_for_eevee("umbreon", generations=(1, 2))
        self.assertGreaterEqual(len(lines), 40)
        seen_line_ids = set()
        for line in lines:
            self.assertNotIn(line.line_id, seen_line_ids)
            seen_line_ids.add(line.line_id)
            self.assertGreaterEqual(len(line.stages), 1)
            prev_commits = -1
            for stage in line.stages:
                self.assertGreaterEqual(stage.dex_id, 1)
                self.assertLessEqual(stage.dex_id, 251)
                self.assertIn(stage.gen, (1, 2))
                self.assertGreater(stage.bst, 100)
                self.assertGreaterEqual(stage.min_commits, prev_commits)
                prev_commits = stage.min_commits

    def test_gen1_filtering(self) -> None:
        lines = catalog_for_eevee("jolteon", generations=(1,))
        for line in lines:
            for stage in line.stages:
                self.assertEqual(stage.gen, 1)

    def test_eeveelutions_resolve(self) -> None:
        for branch in EEVEELUTIONS:
            lines = catalog_for_eevee(branch)
            eevee_line = find_line_by_query(lines, branch)
            self.assertIsNotNone(eevee_line)
            assert eevee_line is not None
            self.assertEqual(eevee_line.stages[-1].slug, branch)

    def test_rarity_tiers_ordered(self) -> None:
        ordered = [
            Rarity.COMMON,
            Rarity.UNCOMMON,
            Rarity.RARE,
            Rarity.PSEUDO,
            Rarity.LEGENDARY,
            Rarity.MYTHIC,
        ]
        ranks = [r.rank for r in ordered]
        self.assertEqual(ranks, sorted(ranks))


if __name__ == "__main__":
    unittest.main()

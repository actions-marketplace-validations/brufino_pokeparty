"""Tests for the complete Gen 1–2 Pokédex catalog (#001–#251) integrity."""

from pathlib import Path
import unittest

from pokeparty.pokedex import (
    BRANCHED_FAMILIES,
    EEVEELUTIONS,
    Rarity,
    all_species,
    build_catalog,
    catalog_for_eevee,
    find_line_by_query,
)
from pokeparty.summary import render_pokedex_markdown


class TestPokedex(unittest.TestCase):
    def test_complete_gen1_and_gen2_coverage(self) -> None:
        species = all_species()
        dex_ids = [s.dex_id for s in species]
        self.assertEqual(len(species), 251)
        self.assertEqual(dex_ids, list(range(1, 252)))

        gen1 = [s for s in species if s.gen == 1]
        gen2 = [s for s in species if s.gen == 2]
        self.assertEqual(len(gen1), 151)
        self.assertEqual(len(gen2), 100)

    def test_all_lines_valid_and_unique(self) -> None:
        lines = build_catalog(generations=(1, 2))
        self.assertGreaterEqual(len(lines), 110)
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

    def test_all_branched_families_resolve_each_branch(self) -> None:
        for fam in BRANCHED_FAMILIES:
            for branch_key in fam.branches:
                lines = build_catalog(branch_choices={fam.line_id: branch_key}, generations=(1, 2))
                matched = find_line_by_query(lines, branch_key)
                self.assertIsNotNone(matched, f"Failed to resolve branch '{branch_key}'")
                assert matched is not None
                self.assertEqual(matched.stages[-1].slug, branch_key)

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

    def test_pokedex_md_matches_catalog(self) -> None:
        pokedex_md = Path(__file__).resolve().parents[1] / "POKEDEX.md"
        if pokedex_md.exists():
            self.assertEqual(pokedex_md.read_text(encoding="utf-8"), render_pokedex_markdown())


if __name__ == "__main__":
    unittest.main()

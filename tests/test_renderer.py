"""Tests for SVG rendering, XML well-formedness, and light/dark theming."""

import unittest
import xml.etree.ElementTree as ET

from pokeparty.engine import build_party_plan
from pokeparty.renderer import render_party_svg
from pokeparty.sprites import SpriteAsset
from pokeparty.summary import render_collection_markdown


class TestRenderer(unittest.TestCase):
    def test_renders_valid_svg_xml_with_dark_mode(self) -> None:
        plan = build_party_plan("brufino", 1322, starter="umbreon")
        fake_sprites = {
            m.species.dex_id: SpriteAsset(
                dex_id=m.species.dex_id,
                mime_type="image/gif",
                data_uri="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7",
                width=48,
                height=48,
            )
            for m in plan.party
        }
        svg = render_party_svg(plan, fake_sprites)
        root = ET.fromstring(svg)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.attrib.get("width"), "900")
        self.assertIn("prefers-color-scheme: dark", svg)
        self.assertIn("Umbreon", svg)
        self.assertIn("1,322 contributions", svg)

    def test_renders_empty_slots_for_early_trainer(self) -> None:
        plan = build_party_plan("starter-dev", 60, starter="charmander")
        svg = render_party_svg(plan, {})
        ET.fromstring(svg)
        self.assertIn("Unlocks at", svg)

    def test_renders_visual_pc_box_markdown(self) -> None:
        plan = build_party_plan("brufino", 1328, starter="umbreon")
        md = render_collection_markdown(plan)
        self.assertIn("Full PC Box (54 Collected)", md)
        self.assertIn("Umbreon", md)
        self.assertIn("sprites/pokemon/197.png", md)


if __name__ == "__main__":
    unittest.main()

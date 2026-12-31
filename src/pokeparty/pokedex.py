"""Curated Generation 1 & 2 Pokédex catalog with canonical BSTs, types, and evolution thresholds."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional, Sequence, Tuple


class Rarity(str, Enum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    PSEUDO = "pseudo"
    LEGENDARY = "legendary"
    MYTHIC = "mythic"

    @property
    def label(self) -> str:
        return {
            Rarity.COMMON: "Common",
            Rarity.UNCOMMON: "Uncommon",
            Rarity.RARE: "Rare",
            Rarity.PSEUDO: "Pseudo-Legendary",
            Rarity.LEGENDARY: "Legendary",
            Rarity.MYTHIC: "Mythic",
        }[self]

    @property
    def short_label(self) -> str:
        return {
            Rarity.COMMON: "Common",
            Rarity.UNCOMMON: "Uncommon",
            Rarity.RARE: "Rare",
            Rarity.PSEUDO: "Pseudo",
            Rarity.LEGENDARY: "Legendary",
            Rarity.MYTHIC: "Mythic",
        }[self]

    @property
    def rank(self) -> int:
        return {
            Rarity.COMMON: 1,
            Rarity.UNCOMMON: 2,
            Rarity.RARE: 3,
            Rarity.PSEUDO: 4,
            Rarity.LEGENDARY: 5,
            Rarity.MYTHIC: 6,
        }[self]

    @property
    def tier_bonus(self) -> int:
        """Power weighting used when auto-selecting a trainer's Best 6."""
        return {
            Rarity.COMMON: 0,
            Rarity.UNCOMMON: 45,
            Rarity.RARE: 110,
            Rarity.PSEUDO: 190,
            Rarity.LEGENDARY: 270,
            Rarity.MYTHIC: 360,
        }[self]

    @property
    def encounter_min_commits(self) -> int:
        """Minimum 12-month contributions required before this rarity enters the encounter pool."""
        return {
            Rarity.COMMON: 0,
            Rarity.UNCOMMON: 250,
            Rarity.RARE: 250,
            Rarity.PSEUDO: 600,
            Rarity.LEGENDARY: 1400,
            Rarity.MYTHIC: 2200,
        }[self]


@dataclass(frozen=True)
class Species:
    dex_id: int
    slug: str
    name: str
    gen: int
    types: Tuple[str, ...]
    bst: int
    rarity: Rarity
    min_commits: int = 0


@dataclass(frozen=True)
class EvolutionLine:
    line_id: str
    unlock_tier: Rarity
    stages: Tuple[Species, ...]

    @property
    def gens(self) -> Tuple[int, ...]:
        return tuple(sorted({s.gen for s in self.stages}))

    def stage_for_commits(self, commits: int) -> Species:
        current = self.stages[0]
        for stage in self.stages[1:]:
            if commits >= stage.min_commits:
                current = stage
        return current

    def next_evolution(self, commits: int) -> Optional[Species]:
        for stage in self.stages[1:]:
            if commits < stage.min_commits:
                return stage
        return None


# Eeveelution branches (Gen 1–2) resolved deterministically per user or via `starter:` override.
EEVEELUTIONS: Dict[str, Species] = {
    "vaporeon": Species(134, "vaporeon", "Vaporeon", 1, ("Water",), 525, Rarity.RARE, 180),
    "jolteon": Species(135, "jolteon", "Jolteon", 1, ("Electric",), 525, Rarity.RARE, 180),
    "flareon": Species(136, "flareon", "Flareon", 1, ("Fire",), 525, Rarity.RARE, 180),
    "espeon": Species(196, "espeon", "Espeon", 2, ("Psychic",), 525, Rarity.RARE, 180),
    "umbreon": Species(197, "umbreon", "Umbreon", 2, ("Dark",), 525, Rarity.RARE, 180),
}

EEVEE_BASE = Species(133, "eevee", "Eevee", 1, ("Normal",), 325, Rarity.COMMON, 0)


def make_eevee_line(branch: str = "umbreon") -> EvolutionLine:
    evo = EEVEELUTIONS.get(branch.lower(), EEVEELUTIONS["umbreon"])
    return EvolutionLine(line_id="eevee", unlock_tier=Rarity.COMMON, stages=(EEVEE_BASE, evo))


BASE_LINES: Tuple[EvolutionLine, ...] = (
    # --- Common Pool: Kanto & Johto Starters ---
    EvolutionLine(
        "bulbasaur",
        Rarity.COMMON,
        (
            Species(1, "bulbasaur", "Bulbasaur", 1, ("Grass", "Poison"), 318, Rarity.COMMON, 0),
            Species(2, "ivysaur", "Ivysaur", 1, ("Grass", "Poison"), 405, Rarity.UNCOMMON, 260),
            Species(3, "venusaur", "Venusaur", 1, ("Grass", "Poison"), 525, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "charmander",
        Rarity.COMMON,
        (
            Species(4, "charmander", "Charmander", 1, ("Fire",), 309, Rarity.COMMON, 0),
            Species(5, "charmeleon", "Charmeleon", 1, ("Fire",), 405, Rarity.UNCOMMON, 260),
            Species(6, "charizard", "Charizard", 1, ("Fire", "Flying"), 534, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "squirtle",
        Rarity.COMMON,
        (
            Species(7, "squirtle", "Squirtle", 1, ("Water",), 314, Rarity.COMMON, 0),
            Species(8, "wartortle", "Wartortle", 1, ("Water",), 405, Rarity.UNCOMMON, 260),
            Species(9, "blastoise", "Blastoise", 1, ("Water",), 530, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "chikorita",
        Rarity.COMMON,
        (
            Species(152, "chikorita", "Chikorita", 2, ("Grass",), 318, Rarity.COMMON, 0),
            Species(153, "bayleef", "Bayleef", 2, ("Grass",), 405, Rarity.UNCOMMON, 260),
            Species(154, "meganium", "Meganium", 2, ("Grass",), 525, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "cyndaquil",
        Rarity.COMMON,
        (
            Species(155, "cyndaquil", "Cyndaquil", 2, ("Fire",), 309, Rarity.COMMON, 0),
            Species(156, "quilava", "Quilava", 2, ("Fire",), 405, Rarity.UNCOMMON, 260),
            Species(157, "typhlosion", "Typhlosion", 2, ("Fire",), 534, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "totodile",
        Rarity.COMMON,
        (
            Species(158, "totodile", "Totodile", 2, ("Water",), 314, Rarity.COMMON, 0),
            Species(159, "croconaw", "Croconaw", 2, ("Water",), 405, Rarity.UNCOMMON, 260),
            Species(160, "feraligatr", "Feraligatr", 2, ("Water",), 530, Rarity.RARE, 650),
        ),
    ),
    # --- Common Pool: Classic Gen 1 & 2 Evolution Lines ---
    EvolutionLine(
        "pikachu",
        Rarity.COMMON,
        (
            Species(172, "pichu", "Pichu", 2, ("Electric",), 205, Rarity.COMMON, 0),
            Species(25, "pikachu", "Pikachu", 1, ("Electric",), 320, Rarity.COMMON, 90),
            Species(26, "raichu", "Raichu", 1, ("Electric",), 485, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "gastly",
        Rarity.COMMON,
        (
            Species(92, "gastly", "Gastly", 1, ("Ghost", "Poison"), 310, Rarity.COMMON, 0),
            Species(93, "haunter", "Haunter", 1, ("Ghost", "Poison"), 405, Rarity.UNCOMMON, 300),
            Species(94, "gengar", "Gengar", 1, ("Ghost", "Poison"), 500, Rarity.RARE, 760),
        ),
    ),
    EvolutionLine(
        "abra",
        Rarity.COMMON,
        (
            Species(63, "abra", "Abra", 1, ("Psychic",), 310, Rarity.COMMON, 0),
            Species(64, "kadabra", "Kadabra", 1, ("Psychic",), 400, Rarity.UNCOMMON, 300),
            Species(65, "alakazam", "Alakazam", 1, ("Psychic",), 500, Rarity.RARE, 760),
        ),
    ),
    EvolutionLine(
        "growlithe",
        Rarity.COMMON,
        (
            Species(58, "growlithe", "Growlithe", 1, ("Fire",), 350, Rarity.COMMON, 0),
            Species(59, "arcanine", "Arcanine", 1, ("Fire",), 555, Rarity.RARE, 620),
        ),
    ),
    EvolutionLine(
        "houndour",
        Rarity.COMMON,
        (
            Species(228, "houndour", "Houndour", 2, ("Dark", "Fire"), 330, Rarity.COMMON, 0),
            Species(229, "houndoom", "Houndoom", 2, ("Dark", "Fire"), 500, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "magikarp",
        Rarity.COMMON,
        (
            Species(129, "magikarp", "Magikarp", 1, ("Water",), 200, Rarity.COMMON, 0),
            Species(130, "gyarados", "Gyarados", 1, ("Water", "Flying"), 540, Rarity.RARE, 600),
        ),
    ),
    EvolutionLine(
        "mareep",
        Rarity.COMMON,
        (
            Species(179, "mareep", "Mareep", 2, ("Electric",), 280, Rarity.COMMON, 0),
            Species(180, "flaaffy", "Flaaffy", 2, ("Electric",), 365, Rarity.UNCOMMON, 240),
            Species(181, "ampharos", "Ampharos", 2, ("Electric",), 510, Rarity.RARE, 600),
        ),
    ),
    EvolutionLine(
        "zubat",
        Rarity.COMMON,
        (
            Species(41, "zubat", "Zubat", 1, ("Poison", "Flying"), 245, Rarity.COMMON, 0),
            Species(42, "golbat", "Golbat", 1, ("Poison", "Flying"), 455, Rarity.UNCOMMON, 260),
            Species(169, "crobat", "Crobat", 2, ("Poison", "Flying"), 535, Rarity.RARE, 660),
        ),
    ),
    EvolutionLine(
        "machop",
        Rarity.COMMON,
        (
            Species(66, "machop", "Machop", 1, ("Fighting",), 305, Rarity.COMMON, 0),
            Species(67, "machoke", "Machoke", 1, ("Fighting",), 405, Rarity.UNCOMMON, 280),
            Species(68, "machamp", "Machamp", 1, ("Fighting",), 505, Rarity.RARE, 700),
        ),
    ),
    EvolutionLine(
        "vulpix",
        Rarity.COMMON,
        (
            Species(37, "vulpix", "Vulpix", 1, ("Fire",), 299, Rarity.COMMON, 0),
            Species(38, "ninetales", "Ninetales", 1, ("Fire",), 505, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "horsea",
        Rarity.COMMON,
        (
            Species(116, "horsea", "Horsea", 1, ("Water",), 295, Rarity.COMMON, 0),
            Species(117, "seadra", "Seadra", 1, ("Water",), 440, Rarity.UNCOMMON, 320),
            Species(230, "kingdra", "Kingdra", 2, ("Water", "Dragon"), 540, Rarity.RARE, 820),
        ),
    ),
    EvolutionLine(
        "nidoran-m",
        Rarity.COMMON,
        (
            Species(32, "nidoran-m", "Nidoran♂", 1, ("Poison",), 273, Rarity.COMMON, 0),
            Species(33, "nidorino", "Nidorino", 1, ("Poison",), 365, Rarity.UNCOMMON, 250),
            Species(34, "nidoking", "Nidoking", 1, ("Poison", "Ground"), 505, Rarity.RARE, 640),
        ),
    ),
    EvolutionLine(
        "staryu",
        Rarity.COMMON,
        (
            Species(120, "staryu", "Staryu", 1, ("Water",), 340, Rarity.COMMON, 0),
            Species(121, "starmie", "Starmie", 1, ("Water", "Psychic"), 520, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "teddiursa",
        Rarity.COMMON,
        (
            Species(216, "teddiursa", "Teddiursa", 2, ("Normal",), 330, Rarity.COMMON, 0),
            Species(217, "ursaring", "Ursaring", 2, ("Normal",), 500, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "phanpy",
        Rarity.COMMON,
        (
            Species(231, "phanpy", "Phanpy", 2, ("Ground",), 330, Rarity.COMMON, 0),
            Species(232, "donphan", "Donphan", 2, ("Ground",), 500, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "wooper",
        Rarity.COMMON,
        (
            Species(194, "wooper", "Wooper", 2, ("Water", "Ground"), 210, Rarity.COMMON, 0),
            Species(195, "quagsire", "Quagsire", 2, ("Water", "Ground"), 430, Rarity.UNCOMMON, 340),
        ),
    ),
    EvolutionLine(
        "poliwag",
        Rarity.COMMON,
        (
            Species(60, "poliwag", "Poliwag", 1, ("Water",), 300, Rarity.COMMON, 0),
            Species(61, "poliwhirl", "Poliwhirl", 1, ("Water",), 385, Rarity.UNCOMMON, 260),
            Species(62, "poliwrath", "Poliwrath", 1, ("Water", "Fighting"), 510, Rarity.RARE, 620),
        ),
    ),
    # --- Uncommon / Rare Find Pool (250+ commits) ---
    EvolutionLine(
        "scyther",
        Rarity.UNCOMMON,
        (
            Species(123, "scyther", "Scyther", 1, ("Bug", "Flying"), 500, Rarity.UNCOMMON, 0),
            Species(212, "scizor", "Scizor", 2, ("Bug", "Steel"), 500, Rarity.RARE, 900),
        ),
    ),
    EvolutionLine(
        "onix",
        Rarity.UNCOMMON,
        (
            Species(95, "onix", "Onix", 1, ("Rock", "Ground"), 385, Rarity.UNCOMMON, 0),
            Species(208, "steelix", "Steelix", 2, ("Steel", "Ground"), 510, Rarity.RARE, 820),
        ),
    ),
    EvolutionLine(
        "heracross",
        Rarity.UNCOMMON,
        (Species(214, "heracross", "Heracross", 2, ("Bug", "Fighting"), 500, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "skarmory",
        Rarity.UNCOMMON,
        (Species(227, "skarmory", "Skarmory", 2, ("Steel", "Flying"), 465, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "sneasel",
        Rarity.UNCOMMON,
        (Species(215, "sneasel", "Sneasel", 2, ("Dark", "Ice"), 430, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "lapras",
        Rarity.UNCOMMON,
        (Species(131, "lapras", "Lapras", 1, ("Water", "Ice"), 535, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "aerodactyl",
        Rarity.UNCOMMON,
        (Species(142, "aerodactyl", "Aerodactyl", 1, ("Rock", "Flying"), 515, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "snorlax",
        Rarity.UNCOMMON,
        (Species(143, "snorlax", "Snorlax", 1, ("Normal",), 540, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "porygon",
        Rarity.UNCOMMON,
        (
            Species(137, "porygon", "Porygon", 1, ("Normal",), 395, Rarity.UNCOMMON, 0),
            Species(233, "porygon2", "Porygon2", 2, ("Normal",), 515, Rarity.RARE, 850),
        ),
    ),
    EvolutionLine(
        "elekid",
        Rarity.UNCOMMON,
        (
            Species(239, "elekid", "Elekid", 2, ("Electric",), 360, Rarity.UNCOMMON, 0),
            Species(125, "electabuzz", "Electabuzz", 1, ("Electric",), 490, Rarity.RARE, 540),
        ),
    ),
    # --- Pseudo-Legendary Pool (600+ commits) ---
    EvolutionLine(
        "dratini",
        Rarity.PSEUDO,
        (
            Species(147, "dratini", "Dratini", 1, ("Dragon",), 300, Rarity.UNCOMMON, 0),
            Species(148, "dragonair", "Dragonair", 1, ("Dragon",), 420, Rarity.RARE, 950),
            Species(149, "dragonite", "Dragonite", 1, ("Dragon", "Flying"), 600, Rarity.PSEUDO, 1450),
        ),
    ),
    EvolutionLine(
        "larvitar",
        Rarity.PSEUDO,
        (
            Species(246, "larvitar", "Larvitar", 2, ("Rock", "Ground"), 300, Rarity.UNCOMMON, 0),
            Species(247, "pupitar", "Pupitar", 2, ("Rock", "Ground"), 410, Rarity.RARE, 950),
            Species(248, "tyranitar", "Tyranitar", 2, ("Rock", "Dark"), 600, Rarity.PSEUDO, 1450),
        ),
    ),
    # --- Legendary Pool (1,400+ commits) ---
    EvolutionLine(
        "articuno",
        Rarity.LEGENDARY,
        (Species(144, "articuno", "Articuno", 1, ("Ice", "Flying"), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "zapdos",
        Rarity.LEGENDARY,
        (Species(145, "zapdos", "Zapdos", 1, ("Electric", "Flying"), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "moltres",
        Rarity.LEGENDARY,
        (Species(146, "moltres", "Moltres", 1, ("Fire", "Flying"), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "raikou",
        Rarity.LEGENDARY,
        (Species(243, "raikou", "Raikou", 2, ("Electric",), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "entei",
        Rarity.LEGENDARY,
        (Species(244, "entei", "Entei", 2, ("Fire",), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "suicune",
        Rarity.LEGENDARY,
        (Species(245, "suicune", "Suicune", 2, ("Water",), 580, Rarity.LEGENDARY, 0),),
    ),
    # --- Mythic / Box Legendary Pool (2,200+ commits) ---
    EvolutionLine(
        "mewtwo",
        Rarity.MYTHIC,
        (Species(150, "mewtwo", "Mewtwo", 1, ("Psychic",), 680, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "lugia",
        Rarity.MYTHIC,
        (Species(249, "lugia", "Lugia", 2, ("Psychic", "Flying"), 680, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "ho-oh",
        Rarity.MYTHIC,
        (Species(250, "ho-oh", "Ho-Oh", 2, ("Fire", "Flying"), 680, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "mew",
        Rarity.MYTHIC,
        (Species(151, "mew", "Mew", 1, ("Psychic",), 600, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "celebi",
        Rarity.MYTHIC,
        (Species(251, "celebi", "Celebi", 2, ("Psychic", "Grass"), 600, Rarity.MYTHIC, 0),),
    ),
)


def catalog_for_eevee(eevee_branch: str = "umbreon", generations: Sequence[int] = (1, 2)) -> Tuple[EvolutionLine, ...]:
    """Return all evolution lines filtered to the requested generations."""
    gen_set = set(generations)
    all_lines = (make_eevee_line(eevee_branch),) + BASE_LINES
    filtered = []
    for line in all_lines:
        stages = tuple(s for s in line.stages if s.gen in gen_set)
        if stages:
            filtered.append(EvolutionLine(line.line_id, line.unlock_tier, stages))
    return tuple(filtered)


def normalize_slug(raw: str) -> str:
    return raw.strip().lower().replace(" ", "-").replace("_", "-")


def find_line_by_query(lines: Sequence[EvolutionLine], query: str) -> Optional[EvolutionLine]:
    """Match a line by line_id, any stage slug, or any stage name."""
    q = normalize_slug(query)
    if not q:
        return None
    for line in lines:
        if line.line_id == q:
            return line
        for stage in line.stages:
            if stage.slug == q or normalize_slug(stage.name) == q:
                return line
    return None

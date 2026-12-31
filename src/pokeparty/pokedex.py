"""Complete Generation 1 & 2 Pokédex catalog (#001–#251) with canonical BSTs, types, and evolution thresholds."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Mapping, Optional, Sequence, Tuple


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


@dataclass(frozen=True)
class BranchedFamily:
    """An evolution family with multiple Gen 1–2 final evolution branches."""

    line_id: str
    unlock_tier: Rarity
    prefix_stages: Tuple[Species, ...]
    branches: Mapping[str, Species]
    default_branch: str

    def resolve(self, branch: Optional[str] = None) -> EvolutionLine:
        key = (branch or self.default_branch).lower()
        final = self.branches.get(key, self.branches[self.default_branch])
        return EvolutionLine(self.line_id, self.unlock_tier, self.prefix_stages + (final,))


def _sp(
    dex_id: int,
    slug: str,
    name: str,
    gen: int,
    types: Tuple[str, ...],
    bst: int,
    rarity: Rarity,
    min_commits: int = 0,
) -> Species:
    return Species(dex_id, slug, name, gen, types, bst, rarity, min_commits)


# --- 5 Branched Evolution Families in Gen 1 & Gen 2 ---

BRANCHED_FAMILIES: Tuple[BranchedFamily, ...] = (
    BranchedFamily(
        line_id="eevee",
        unlock_tier=Rarity.COMMON,
        prefix_stages=(_sp(133, "eevee", "Eevee", 1, ("Normal",), 325, Rarity.COMMON, 0),),
        branches={
            "vaporeon": _sp(134, "vaporeon", "Vaporeon", 1, ("Water",), 525, Rarity.RARE, 180),
            "jolteon": _sp(135, "jolteon", "Jolteon", 1, ("Electric",), 525, Rarity.RARE, 180),
            "flareon": _sp(136, "flareon", "Flareon", 1, ("Fire",), 525, Rarity.RARE, 180),
            "espeon": _sp(196, "espeon", "Espeon", 2, ("Psychic",), 525, Rarity.RARE, 180),
            "umbreon": _sp(197, "umbreon", "Umbreon", 2, ("Dark",), 525, Rarity.RARE, 180),
        },
        default_branch="umbreon",
    ),
    BranchedFamily(
        line_id="oddish",
        unlock_tier=Rarity.COMMON,
        prefix_stages=(
            _sp(43, "oddish", "Oddish", 1, ("Grass", "Poison"), 320, Rarity.COMMON, 0),
            _sp(44, "gloom", "Gloom", 1, ("Grass", "Poison"), 395, Rarity.UNCOMMON, 240),
        ),
        branches={
            "vileplume": _sp(45, "vileplume", "Vileplume", 1, ("Grass", "Poison"), 490, Rarity.RARE, 540),
            "bellossom": _sp(182, "bellossom", "Bellossom", 2, ("Grass",), 490, Rarity.RARE, 540),
        },
        default_branch="vileplume",
    ),
    BranchedFamily(
        line_id="poliwag",
        unlock_tier=Rarity.COMMON,
        prefix_stages=(
            _sp(60, "poliwag", "Poliwag", 1, ("Water",), 300, Rarity.COMMON, 0),
            _sp(61, "poliwhirl", "Poliwhirl", 1, ("Water",), 385, Rarity.UNCOMMON, 260),
        ),
        branches={
            "poliwrath": _sp(62, "poliwrath", "Poliwrath", 1, ("Water", "Fighting"), 510, Rarity.RARE, 620),
            "politoed": _sp(186, "politoed", "Politoed", 2, ("Water",), 500, Rarity.RARE, 620),
        },
        default_branch="poliwrath",
    ),
    BranchedFamily(
        line_id="slowpoke",
        unlock_tier=Rarity.COMMON,
        prefix_stages=(_sp(79, "slowpoke", "Slowpoke", 1, ("Water", "Psychic"), 315, Rarity.COMMON, 0),),
        branches={
            "slowbro": _sp(80, "slowbro", "Slowbro", 1, ("Water", "Psychic"), 490, Rarity.RARE, 520),
            "slowking": _sp(199, "slowking", "Slowking", 2, ("Water", "Psychic"), 490, Rarity.RARE, 560),
        },
        default_branch="slowbro",
    ),
    BranchedFamily(
        line_id="tyrogue",
        unlock_tier=Rarity.UNCOMMON,
        prefix_stages=(_sp(236, "tyrogue", "Tyrogue", 2, ("Fighting",), 210, Rarity.UNCOMMON, 0),),
        branches={
            "hitmonlee": _sp(106, "hitmonlee", "Hitmonlee", 1, ("Fighting",), 455, Rarity.RARE, 480),
            "hitmonchan": _sp(107, "hitmonchan", "Hitmonchan", 1, ("Fighting",), 455, Rarity.RARE, 480),
            "hitmontop": _sp(237, "hitmontop", "Hitmontop", 2, ("Fighting",), 455, Rarity.RARE, 480),
        },
        default_branch="hitmonlee",
    ),
)

EEVEELUTIONS: Mapping[str, Species] = BRANCHED_FAMILIES[0].branches


# --- All Linear & Single-Stage Evolution Lines in Gen 1 & Gen 2 ---

LINEAR_LINES: Tuple[EvolutionLine, ...] = (
    # =====================================================================
    # COMMON POOL (0+ commits): Kanto & Johto Starters + Route Families
    # =====================================================================
    EvolutionLine(
        "bulbasaur",
        Rarity.COMMON,
        (
            _sp(1, "bulbasaur", "Bulbasaur", 1, ("Grass", "Poison"), 318, Rarity.COMMON, 0),
            _sp(2, "ivysaur", "Ivysaur", 1, ("Grass", "Poison"), 405, Rarity.UNCOMMON, 260),
            _sp(3, "venusaur", "Venusaur", 1, ("Grass", "Poison"), 525, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "charmander",
        Rarity.COMMON,
        (
            _sp(4, "charmander", "Charmander", 1, ("Fire",), 309, Rarity.COMMON, 0),
            _sp(5, "charmeleon", "Charmeleon", 1, ("Fire",), 405, Rarity.UNCOMMON, 260),
            _sp(6, "charizard", "Charizard", 1, ("Fire", "Flying"), 534, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "squirtle",
        Rarity.COMMON,
        (
            _sp(7, "squirtle", "Squirtle", 1, ("Water",), 314, Rarity.COMMON, 0),
            _sp(8, "wartortle", "Wartortle", 1, ("Water",), 405, Rarity.UNCOMMON, 260),
            _sp(9, "blastoise", "Blastoise", 1, ("Water",), 530, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "caterpie",
        Rarity.COMMON,
        (
            _sp(10, "caterpie", "Caterpie", 1, ("Bug",), 195, Rarity.COMMON, 0),
            _sp(11, "metapod", "Metapod", 1, ("Bug",), 205, Rarity.COMMON, 60),
            _sp(12, "butterfree", "Butterfree", 1, ("Bug", "Flying"), 395, Rarity.UNCOMMON, 180),
        ),
    ),
    EvolutionLine(
        "weedle",
        Rarity.COMMON,
        (
            _sp(13, "weedle", "Weedle", 1, ("Bug", "Poison"), 195, Rarity.COMMON, 0),
            _sp(14, "kakuna", "Kakuna", 1, ("Bug", "Poison"), 205, Rarity.COMMON, 60),
            _sp(15, "beedrill", "Beedrill", 1, ("Bug", "Poison"), 395, Rarity.UNCOMMON, 180),
        ),
    ),
    EvolutionLine(
        "pidgey",
        Rarity.COMMON,
        (
            _sp(16, "pidgey", "Pidgey", 1, ("Normal", "Flying"), 251, Rarity.COMMON, 0),
            _sp(17, "pidgeotto", "Pidgeotto", 1, ("Normal", "Flying"), 349, Rarity.COMMON, 180),
            _sp(18, "pidgeot", "Pidgeot", 1, ("Normal", "Flying"), 479, Rarity.RARE, 480),
        ),
    ),
    EvolutionLine(
        "rattata",
        Rarity.COMMON,
        (
            _sp(19, "rattata", "Rattata", 1, ("Normal",), 253, Rarity.COMMON, 0),
            _sp(20, "raticate", "Raticate", 1, ("Normal",), 413, Rarity.UNCOMMON, 240),
        ),
    ),
    EvolutionLine(
        "spearow",
        Rarity.COMMON,
        (
            _sp(21, "spearow", "Spearow", 1, ("Normal", "Flying"), 262, Rarity.COMMON, 0),
            _sp(22, "fearow", "Fearow", 1, ("Normal", "Flying"), 442, Rarity.UNCOMMON, 260),
        ),
    ),
    EvolutionLine(
        "ekans",
        Rarity.COMMON,
        (
            _sp(23, "ekans", "Ekans", 1, ("Poison",), 288, Rarity.COMMON, 0),
            _sp(24, "arbok", "Arbok", 1, ("Poison",), 448, Rarity.UNCOMMON, 280),
        ),
    ),
    EvolutionLine(
        "pikachu",
        Rarity.COMMON,
        (
            _sp(172, "pichu", "Pichu", 2, ("Electric",), 205, Rarity.COMMON, 0),
            _sp(25, "pikachu", "Pikachu", 1, ("Electric",), 320, Rarity.COMMON, 90),
            _sp(26, "raichu", "Raichu", 1, ("Electric",), 485, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "sandshrew",
        Rarity.COMMON,
        (
            _sp(27, "sandshrew", "Sandshrew", 1, ("Ground",), 300, Rarity.COMMON, 0),
            _sp(28, "sandslash", "Sandslash", 1, ("Ground",), 450, Rarity.UNCOMMON, 300),
        ),
    ),
    EvolutionLine(
        "nidoran-f",
        Rarity.COMMON,
        (
            _sp(29, "nidoran-f", "Nidoran♀", 1, ("Poison",), 275, Rarity.COMMON, 0),
            _sp(30, "nidorina", "Nidorina", 1, ("Poison",), 365, Rarity.UNCOMMON, 250),
            _sp(31, "nidoqueen", "Nidoqueen", 1, ("Poison", "Ground"), 505, Rarity.RARE, 640),
        ),
    ),
    EvolutionLine(
        "nidoran-m",
        Rarity.COMMON,
        (
            _sp(32, "nidoran-m", "Nidoran♂", 1, ("Poison",), 273, Rarity.COMMON, 0),
            _sp(33, "nidorino", "Nidorino", 1, ("Poison",), 365, Rarity.UNCOMMON, 250),
            _sp(34, "nidoking", "Nidoking", 1, ("Poison", "Ground"), 505, Rarity.RARE, 640),
        ),
    ),
    EvolutionLine(
        "cleffa",
        Rarity.COMMON,
        (
            _sp(173, "cleffa", "Cleffa", 2, ("Normal",), 218, Rarity.COMMON, 0),
            _sp(35, "clefairy", "Clefairy", 1, ("Normal",), 323, Rarity.COMMON, 120),
            _sp(36, "clefable", "Clefable", 1, ("Normal",), 483, Rarity.RARE, 500),
        ),
    ),
    EvolutionLine(
        "vulpix",
        Rarity.COMMON,
        (
            _sp(37, "vulpix", "Vulpix", 1, ("Fire",), 299, Rarity.COMMON, 0),
            _sp(38, "ninetales", "Ninetales", 1, ("Fire",), 505, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "igglybuff",
        Rarity.COMMON,
        (
            _sp(174, "igglybuff", "Igglybuff", 2, ("Normal",), 210, Rarity.COMMON, 0),
            _sp(39, "jigglypuff", "Jigglypuff", 1, ("Normal",), 270, Rarity.COMMON, 110),
            _sp(40, "wigglytuff", "Wigglytuff", 1, ("Normal",), 435, Rarity.UNCOMMON, 420),
        ),
    ),
    EvolutionLine(
        "zubat",
        Rarity.COMMON,
        (
            _sp(41, "zubat", "Zubat", 1, ("Poison", "Flying"), 245, Rarity.COMMON, 0),
            _sp(42, "golbat", "Golbat", 1, ("Poison", "Flying"), 455, Rarity.UNCOMMON, 260),
            _sp(169, "crobat", "Crobat", 2, ("Poison", "Flying"), 535, Rarity.RARE, 660),
        ),
    ),
    EvolutionLine(
        "paras",
        Rarity.COMMON,
        (
            _sp(46, "paras", "Paras", 1, ("Bug", "Grass"), 285, Rarity.COMMON, 0),
            _sp(47, "parasect", "Parasect", 1, ("Bug", "Grass"), 405, Rarity.UNCOMMON, 260),
        ),
    ),
    EvolutionLine(
        "venonat",
        Rarity.COMMON,
        (
            _sp(48, "venonat", "Venonat", 1, ("Bug", "Poison"), 305, Rarity.COMMON, 0),
            _sp(49, "venomoth", "Venomoth", 1, ("Bug", "Poison"), 450, Rarity.UNCOMMON, 320),
        ),
    ),
    EvolutionLine(
        "diglett",
        Rarity.COMMON,
        (
            _sp(50, "diglett", "Diglett", 1, ("Ground",), 265, Rarity.COMMON, 0),
            _sp(51, "dugtrio", "Dugtrio", 1, ("Ground",), 425, Rarity.UNCOMMON, 280),
        ),
    ),
    EvolutionLine(
        "meowth",
        Rarity.COMMON,
        (
            _sp(52, "meowth", "Meowth", 1, ("Normal",), 290, Rarity.COMMON, 0),
            _sp(53, "persian", "Persian", 1, ("Normal",), 440, Rarity.UNCOMMON, 300),
        ),
    ),
    EvolutionLine(
        "psyduck",
        Rarity.COMMON,
        (
            _sp(54, "psyduck", "Psyduck", 1, ("Water",), 320, Rarity.COMMON, 0),
            _sp(55, "golduck", "Golduck", 1, ("Water",), 500, Rarity.RARE, 500),
        ),
    ),
    EvolutionLine(
        "mankey",
        Rarity.COMMON,
        (
            _sp(56, "mankey", "Mankey", 1, ("Fighting",), 305, Rarity.COMMON, 0),
            _sp(57, "primeape", "Primeape", 1, ("Fighting",), 455, Rarity.UNCOMMON, 320),
        ),
    ),
    EvolutionLine(
        "growlithe",
        Rarity.COMMON,
        (
            _sp(58, "growlithe", "Growlithe", 1, ("Fire",), 350, Rarity.COMMON, 0),
            _sp(59, "arcanine", "Arcanine", 1, ("Fire",), 555, Rarity.RARE, 620),
        ),
    ),
    EvolutionLine(
        "abra",
        Rarity.COMMON,
        (
            _sp(63, "abra", "Abra", 1, ("Psychic",), 310, Rarity.COMMON, 0),
            _sp(64, "kadabra", "Kadabra", 1, ("Psychic",), 400, Rarity.UNCOMMON, 300),
            _sp(65, "alakazam", "Alakazam", 1, ("Psychic",), 500, Rarity.RARE, 760),
        ),
    ),
    EvolutionLine(
        "machop",
        Rarity.COMMON,
        (
            _sp(66, "machop", "Machop", 1, ("Fighting",), 305, Rarity.COMMON, 0),
            _sp(67, "machoke", "Machoke", 1, ("Fighting",), 405, Rarity.UNCOMMON, 280),
            _sp(68, "machamp", "Machamp", 1, ("Fighting",), 505, Rarity.RARE, 700),
        ),
    ),
    EvolutionLine(
        "bellsprout",
        Rarity.COMMON,
        (
            _sp(69, "bellsprout", "Bellsprout", 1, ("Grass", "Poison"), 300, Rarity.COMMON, 0),
            _sp(70, "weepinbell", "Weepinbell", 1, ("Grass", "Poison"), 390, Rarity.UNCOMMON, 240),
            _sp(71, "victreebel", "Victreebel", 1, ("Grass", "Poison"), 490, Rarity.RARE, 540),
        ),
    ),
    EvolutionLine(
        "tentacool",
        Rarity.COMMON,
        (
            _sp(72, "tentacool", "Tentacool", 1, ("Water", "Poison"), 335, Rarity.COMMON, 0),
            _sp(73, "tentacruel", "Tentacruel", 1, ("Water", "Poison"), 515, Rarity.RARE, 540),
        ),
    ),
    EvolutionLine(
        "geodude",
        Rarity.COMMON,
        (
            _sp(74, "geodude", "Geodude", 1, ("Rock", "Ground"), 300, Rarity.COMMON, 0),
            _sp(75, "graveler", "Graveler", 1, ("Rock", "Ground"), 390, Rarity.UNCOMMON, 260),
            _sp(76, "golem", "Golem", 1, ("Rock", "Ground"), 495, Rarity.RARE, 600),
        ),
    ),
    EvolutionLine(
        "ponyta",
        Rarity.COMMON,
        (
            _sp(77, "ponyta", "Ponyta", 1, ("Fire",), 410, Rarity.COMMON, 0),
            _sp(78, "rapidash", "Rapidash", 1, ("Fire",), 500, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "magnemite",
        Rarity.COMMON,
        (
            _sp(81, "magnemite", "Magnemite", 1, ("Electric", "Steel"), 325, Rarity.COMMON, 0),
            _sp(82, "magneton", "Magneton", 1, ("Electric", "Steel"), 465, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "farfetchd",
        Rarity.COMMON,
        (_sp(83, "farfetchd", "Farfetch'd", 1, ("Normal", "Flying"), 377, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "doduo",
        Rarity.COMMON,
        (
            _sp(84, "doduo", "Doduo", 1, ("Normal", "Flying"), 310, Rarity.COMMON, 0),
            _sp(85, "dodrio", "Dodrio", 1, ("Normal", "Flying"), 470, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "seel",
        Rarity.COMMON,
        (
            _sp(86, "seel", "Seel", 1, ("Water",), 325, Rarity.COMMON, 0),
            _sp(87, "dewgong", "Dewgong", 1, ("Water", "Ice"), 475, Rarity.UNCOMMON, 380),
        ),
    ),
    EvolutionLine(
        "grimer",
        Rarity.COMMON,
        (
            _sp(88, "grimer", "Grimer", 1, ("Poison",), 325, Rarity.COMMON, 0),
            _sp(89, "muk", "Muk", 1, ("Poison",), 500, Rarity.RARE, 500),
        ),
    ),
    EvolutionLine(
        "shellder",
        Rarity.COMMON,
        (
            _sp(90, "shellder", "Shellder", 1, ("Water",), 305, Rarity.COMMON, 0),
            _sp(91, "cloyster", "Cloyster", 1, ("Water", "Ice"), 525, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "gastly",
        Rarity.COMMON,
        (
            _sp(92, "gastly", "Gastly", 1, ("Ghost", "Poison"), 310, Rarity.COMMON, 0),
            _sp(93, "haunter", "Haunter", 1, ("Ghost", "Poison"), 405, Rarity.UNCOMMON, 300),
            _sp(94, "gengar", "Gengar", 1, ("Ghost", "Poison"), 500, Rarity.RARE, 760),
        ),
    ),
    EvolutionLine(
        "drowzee",
        Rarity.COMMON,
        (
            _sp(96, "drowzee", "Drowzee", 1, ("Psychic",), 328, Rarity.COMMON, 0),
            _sp(97, "hypno", "Hypno", 1, ("Psychic",), 483, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "krabby",
        Rarity.COMMON,
        (
            _sp(98, "krabby", "Krabby", 1, ("Water",), 325, Rarity.COMMON, 0),
            _sp(99, "kingler", "Kingler", 1, ("Water",), 475, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "voltorb",
        Rarity.COMMON,
        (
            _sp(100, "voltorb", "Voltorb", 1, ("Electric",), 330, Rarity.COMMON, 0),
            _sp(101, "electrode", "Electrode", 1, ("Electric",), 490, Rarity.UNCOMMON, 380),
        ),
    ),
    EvolutionLine(
        "exeggcute",
        Rarity.COMMON,
        (
            _sp(102, "exeggcute", "Exeggcute", 1, ("Grass", "Psychic"), 325, Rarity.COMMON, 0),
            _sp(103, "exeggutor", "Exeggutor", 1, ("Grass", "Psychic"), 530, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "cubone",
        Rarity.COMMON,
        (
            _sp(104, "cubone", "Cubone", 1, ("Ground",), 320, Rarity.COMMON, 0),
            _sp(105, "marowak", "Marowak", 1, ("Ground",), 425, Rarity.UNCOMMON, 300),
        ),
    ),
    EvolutionLine(
        "koffing",
        Rarity.COMMON,
        (
            _sp(109, "koffing", "Koffing", 1, ("Poison",), 340, Rarity.COMMON, 0),
            _sp(110, "weezing", "Weezing", 1, ("Poison",), 490, Rarity.UNCOMMON, 400),
        ),
    ),
    EvolutionLine(
        "rhyhorn",
        Rarity.COMMON,
        (
            _sp(111, "rhyhorn", "Rhyhorn", 1, ("Ground", "Rock"), 345, Rarity.COMMON, 0),
            _sp(112, "rhydon", "Rhydon", 1, ("Ground", "Rock"), 485, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "horsea",
        Rarity.COMMON,
        (
            _sp(116, "horsea", "Horsea", 1, ("Water",), 295, Rarity.COMMON, 0),
            _sp(117, "seadra", "Seadra", 1, ("Water",), 440, Rarity.UNCOMMON, 320),
            _sp(230, "kingdra", "Kingdra", 2, ("Water", "Dragon"), 540, Rarity.RARE, 820),
        ),
    ),
    EvolutionLine(
        "goldeen",
        Rarity.COMMON,
        (
            _sp(118, "goldeen", "Goldeen", 1, ("Water",), 320, Rarity.COMMON, 0),
            _sp(119, "seaking", "Seaking", 1, ("Water",), 450, Rarity.UNCOMMON, 320),
        ),
    ),
    EvolutionLine(
        "staryu",
        Rarity.COMMON,
        (
            _sp(120, "staryu", "Staryu", 1, ("Water",), 340, Rarity.COMMON, 0),
            _sp(121, "starmie", "Starmie", 1, ("Water", "Psychic"), 520, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "magikarp",
        Rarity.COMMON,
        (
            _sp(129, "magikarp", "Magikarp", 1, ("Water",), 200, Rarity.COMMON, 0),
            _sp(130, "gyarados", "Gyarados", 1, ("Water", "Flying"), 540, Rarity.RARE, 600),
        ),
    ),
    EvolutionLine(
        "chikorita",
        Rarity.COMMON,
        (
            _sp(152, "chikorita", "Chikorita", 2, ("Grass",), 318, Rarity.COMMON, 0),
            _sp(153, "bayleef", "Bayleef", 2, ("Grass",), 405, Rarity.UNCOMMON, 260),
            _sp(154, "meganium", "Meganium", 2, ("Grass",), 525, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "cyndaquil",
        Rarity.COMMON,
        (
            _sp(155, "cyndaquil", "Cyndaquil", 2, ("Fire",), 309, Rarity.COMMON, 0),
            _sp(156, "quilava", "Quilava", 2, ("Fire",), 405, Rarity.UNCOMMON, 260),
            _sp(157, "typhlosion", "Typhlosion", 2, ("Fire",), 534, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "totodile",
        Rarity.COMMON,
        (
            _sp(158, "totodile", "Totodile", 2, ("Water",), 314, Rarity.COMMON, 0),
            _sp(159, "croconaw", "Croconaw", 2, ("Water",), 405, Rarity.UNCOMMON, 260),
            _sp(160, "feraligatr", "Feraligatr", 2, ("Water",), 530, Rarity.RARE, 650),
        ),
    ),
    EvolutionLine(
        "sentret",
        Rarity.COMMON,
        (
            _sp(161, "sentret", "Sentret", 2, ("Normal",), 215, Rarity.COMMON, 0),
            _sp(162, "furret", "Furret", 2, ("Normal",), 415, Rarity.UNCOMMON, 220),
        ),
    ),
    EvolutionLine(
        "hoothoot",
        Rarity.COMMON,
        (
            _sp(163, "hoothoot", "Hoothoot", 2, ("Normal", "Flying"), 262, Rarity.COMMON, 0),
            _sp(164, "noctowl", "Noctowl", 2, ("Normal", "Flying"), 452, Rarity.UNCOMMON, 280),
        ),
    ),
    EvolutionLine(
        "ledyba",
        Rarity.COMMON,
        (
            _sp(165, "ledyba", "Ledyba", 2, ("Bug", "Flying"), 265, Rarity.COMMON, 0),
            _sp(166, "ledian", "Ledian", 2, ("Bug", "Flying"), 390, Rarity.UNCOMMON, 220),
        ),
    ),
    EvolutionLine(
        "spinarak",
        Rarity.COMMON,
        (
            _sp(167, "spinarak", "Spinarak", 2, ("Bug", "Poison"), 250, Rarity.COMMON, 0),
            _sp(168, "ariados", "Ariados", 2, ("Bug", "Poison"), 400, Rarity.UNCOMMON, 240),
        ),
    ),
    EvolutionLine(
        "chinchou",
        Rarity.COMMON,
        (
            _sp(170, "chinchou", "Chinchou", 2, ("Water", "Electric"), 330, Rarity.COMMON, 0),
            _sp(171, "lanturn", "Lanturn", 2, ("Water", "Electric"), 460, Rarity.UNCOMMON, 340),
        ),
    ),
    EvolutionLine(
        "togepi",
        Rarity.COMMON,
        (
            _sp(175, "togepi", "Togepi", 2, ("Normal",), 245, Rarity.COMMON, 0),
            _sp(176, "togetic", "Togetic", 2, ("Normal", "Flying"), 405, Rarity.UNCOMMON, 320),
        ),
    ),
    EvolutionLine(
        "natu",
        Rarity.COMMON,
        (
            _sp(177, "natu", "Natu", 2, ("Psychic", "Flying"), 320, Rarity.COMMON, 0),
            _sp(178, "xatu", "Xatu", 2, ("Psychic", "Flying"), 470, Rarity.UNCOMMON, 340),
        ),
    ),
    EvolutionLine(
        "mareep",
        Rarity.COMMON,
        (
            _sp(179, "mareep", "Mareep", 2, ("Electric",), 280, Rarity.COMMON, 0),
            _sp(180, "flaaffy", "Flaaffy", 2, ("Electric",), 365, Rarity.UNCOMMON, 240),
            _sp(181, "ampharos", "Ampharos", 2, ("Electric",), 510, Rarity.RARE, 600),
        ),
    ),
    EvolutionLine(
        "marill",
        Rarity.COMMON,
        (
            _sp(183, "marill", "Marill", 2, ("Water",), 250, Rarity.COMMON, 0),
            _sp(184, "azumarill", "Azumarill", 2, ("Water",), 420, Rarity.UNCOMMON, 280),
        ),
    ),
    EvolutionLine(
        "hoppip",
        Rarity.COMMON,
        (
            _sp(187, "hoppip", "Hoppip", 2, ("Grass", "Flying"), 250, Rarity.COMMON, 0),
            _sp(188, "skiploom", "Skiploom", 2, ("Grass", "Flying"), 340, Rarity.COMMON, 160),
            _sp(189, "jumpluff", "Jumpluff", 2, ("Grass", "Flying"), 460, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "aipom",
        Rarity.COMMON,
        (_sp(190, "aipom", "Aipom", 2, ("Normal",), 360, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "sunkern",
        Rarity.COMMON,
        (
            _sp(191, "sunkern", "Sunkern", 2, ("Grass",), 180, Rarity.COMMON, 0),
            _sp(192, "sunflora", "Sunflora", 2, ("Grass",), 425, Rarity.UNCOMMON, 240),
        ),
    ),
    EvolutionLine(
        "yanma",
        Rarity.COMMON,
        (_sp(193, "yanma", "Yanma", 2, ("Bug", "Flying"), 390, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "wooper",
        Rarity.COMMON,
        (
            _sp(194, "wooper", "Wooper", 2, ("Water", "Ground"), 210, Rarity.COMMON, 0),
            _sp(195, "quagsire", "Quagsire", 2, ("Water", "Ground"), 430, Rarity.UNCOMMON, 300),
        ),
    ),
    EvolutionLine(
        "murkrow",
        Rarity.COMMON,
        (_sp(198, "murkrow", "Murkrow", 2, ("Dark", "Flying"), 405, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "unown",
        Rarity.COMMON,
        (_sp(201, "unown", "Unown", 2, ("Psychic",), 336, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "pineco",
        Rarity.COMMON,
        (
            _sp(204, "pineco", "Pineco", 2, ("Bug",), 290, Rarity.COMMON, 0),
            _sp(205, "forretress", "Forretress", 2, ("Bug", "Steel"), 465, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "dunsparce",
        Rarity.COMMON,
        (_sp(206, "dunsparce", "Dunsparce", 2, ("Normal",), 415, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "snubbull",
        Rarity.COMMON,
        (
            _sp(209, "snubbull", "Snubbull", 2, ("Normal",), 300, Rarity.COMMON, 0),
            _sp(210, "granbull", "Granbull", 2, ("Normal",), 450, Rarity.UNCOMMON, 320),
        ),
    ),
    EvolutionLine(
        "teddiursa",
        Rarity.COMMON,
        (
            _sp(216, "teddiursa", "Teddiursa", 2, ("Normal",), 330, Rarity.COMMON, 0),
            _sp(217, "ursaring", "Ursaring", 2, ("Normal",), 500, Rarity.RARE, 520),
        ),
    ),
    EvolutionLine(
        "slugma",
        Rarity.COMMON,
        (
            _sp(218, "slugma", "Slugma", 2, ("Fire",), 250, Rarity.COMMON, 0),
            _sp(219, "magcargo", "Magcargo", 2, ("Fire", "Rock"), 430, Rarity.UNCOMMON, 340),
        ),
    ),
    EvolutionLine(
        "swinub",
        Rarity.COMMON,
        (
            _sp(220, "swinub", "Swinub", 2, ("Ice", "Ground"), 250, Rarity.COMMON, 0),
            _sp(221, "piloswine", "Piloswine", 2, ("Ice", "Ground"), 450, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "corsola",
        Rarity.COMMON,
        (_sp(222, "corsola", "Corsola", 2, ("Water", "Rock"), 410, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "remoraid",
        Rarity.COMMON,
        (
            _sp(223, "remoraid", "Remoraid", 2, ("Water",), 300, Rarity.COMMON, 0),
            _sp(224, "octillery", "Octillery", 2, ("Water",), 480, Rarity.UNCOMMON, 360),
        ),
    ),
    EvolutionLine(
        "delibird",
        Rarity.COMMON,
        (_sp(225, "delibird", "Delibird", 2, ("Ice", "Flying"), 330, Rarity.COMMON, 0),),
    ),
    EvolutionLine(
        "houndour",
        Rarity.COMMON,
        (
            _sp(228, "houndour", "Houndour", 2, ("Dark", "Fire"), 330, Rarity.COMMON, 0),
            _sp(229, "houndoom", "Houndoom", 2, ("Dark", "Fire"), 500, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "phanpy",
        Rarity.COMMON,
        (
            _sp(231, "phanpy", "Phanpy", 2, ("Ground",), 330, Rarity.COMMON, 0),
            _sp(232, "donphan", "Donphan", 2, ("Ground",), 500, Rarity.RARE, 520),
        ),
    ),
    # =====================================================================
    # UNCOMMON / RARE-FIND POOL (250+ commits): Fossils, Special Encounters
    # =====================================================================
    EvolutionLine(
        "onix",
        Rarity.UNCOMMON,
        (
            _sp(95, "onix", "Onix", 1, ("Rock", "Ground"), 385, Rarity.UNCOMMON, 0),
            _sp(208, "steelix", "Steelix", 2, ("Steel", "Ground"), 510, Rarity.RARE, 820),
        ),
    ),
    EvolutionLine(
        "lickitung",
        Rarity.UNCOMMON,
        (_sp(108, "lickitung", "Lickitung", 1, ("Normal",), 385, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "chansey",
        Rarity.UNCOMMON,
        (
            _sp(113, "chansey", "Chansey", 1, ("Normal",), 450, Rarity.UNCOMMON, 0),
            _sp(242, "blissey", "Blissey", 2, ("Normal",), 540, Rarity.RARE, 820),
        ),
    ),
    EvolutionLine(
        "tangela",
        Rarity.UNCOMMON,
        (_sp(114, "tangela", "Tangela", 1, ("Grass",), 435, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "kangaskhan",
        Rarity.UNCOMMON,
        (_sp(115, "kangaskhan", "Kangaskhan", 1, ("Normal",), 490, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "mr-mime",
        Rarity.UNCOMMON,
        (_sp(122, "mr-mime", "Mr. Mime", 1, ("Psychic",), 460, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "scyther",
        Rarity.UNCOMMON,
        (
            _sp(123, "scyther", "Scyther", 1, ("Bug", "Flying"), 500, Rarity.UNCOMMON, 0),
            _sp(212, "scizor", "Scizor", 2, ("Bug", "Steel"), 500, Rarity.RARE, 900),
        ),
    ),
    EvolutionLine(
        "smoochum",
        Rarity.UNCOMMON,
        (
            _sp(238, "smoochum", "Smoochum", 2, ("Ice", "Psychic"), 305, Rarity.UNCOMMON, 0),
            _sp(124, "jynx", "Jynx", 1, ("Ice", "Psychic"), 455, Rarity.UNCOMMON, 460),
        ),
    ),
    EvolutionLine(
        "elekid",
        Rarity.UNCOMMON,
        (
            _sp(239, "elekid", "Elekid", 2, ("Electric",), 360, Rarity.UNCOMMON, 0),
            _sp(125, "electabuzz", "Electabuzz", 1, ("Electric",), 490, Rarity.RARE, 540),
        ),
    ),
    EvolutionLine(
        "magby",
        Rarity.UNCOMMON,
        (
            _sp(240, "magby", "Magby", 2, ("Fire",), 365, Rarity.UNCOMMON, 0),
            _sp(126, "magmar", "Magmar", 1, ("Fire",), 495, Rarity.RARE, 540),
        ),
    ),
    EvolutionLine(
        "pinsir",
        Rarity.UNCOMMON,
        (_sp(127, "pinsir", "Pinsir", 1, ("Bug",), 500, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "tauros",
        Rarity.UNCOMMON,
        (_sp(128, "tauros", "Tauros", 1, ("Normal",), 490, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "lapras",
        Rarity.UNCOMMON,
        (_sp(131, "lapras", "Lapras", 1, ("Water", "Ice"), 535, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "ditto",
        Rarity.UNCOMMON,
        (_sp(132, "ditto", "Ditto", 1, ("Normal",), 288, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "porygon",
        Rarity.UNCOMMON,
        (
            _sp(137, "porygon", "Porygon", 1, ("Normal",), 395, Rarity.UNCOMMON, 0),
            _sp(233, "porygon2", "Porygon2", 2, ("Normal",), 515, Rarity.RARE, 850),
        ),
    ),
    EvolutionLine(
        "omanyte",
        Rarity.UNCOMMON,
        (
            _sp(138, "omanyte", "Omanyte", 1, ("Rock", "Water"), 355, Rarity.UNCOMMON, 0),
            _sp(139, "omastar", "Omastar", 1, ("Rock", "Water"), 495, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "kabuto",
        Rarity.UNCOMMON,
        (
            _sp(140, "kabuto", "Kabuto", 1, ("Rock", "Water"), 355, Rarity.UNCOMMON, 0),
            _sp(141, "kabutops", "Kabutops", 1, ("Rock", "Water"), 495, Rarity.RARE, 560),
        ),
    ),
    EvolutionLine(
        "aerodactyl",
        Rarity.UNCOMMON,
        (_sp(142, "aerodactyl", "Aerodactyl", 1, ("Rock", "Flying"), 515, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "snorlax",
        Rarity.UNCOMMON,
        (_sp(143, "snorlax", "Snorlax", 1, ("Normal",), 540, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "sudowoodo",
        Rarity.UNCOMMON,
        (_sp(185, "sudowoodo", "Sudowoodo", 2, ("Rock",), 410, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "misdreavus",
        Rarity.UNCOMMON,
        (_sp(200, "misdreavus", "Misdreavus", 2, ("Ghost",), 435, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "wobbuffet",
        Rarity.UNCOMMON,
        (_sp(202, "wobbuffet", "Wobbuffet", 2, ("Psychic",), 405, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "girafarig",
        Rarity.UNCOMMON,
        (_sp(203, "girafarig", "Girafarig", 2, ("Normal", "Psychic"), 455, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "gligar",
        Rarity.UNCOMMON,
        (_sp(207, "gligar", "Gligar", 2, ("Ground", "Flying"), 430, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "qwilfish",
        Rarity.UNCOMMON,
        (_sp(211, "qwilfish", "Qwilfish", 2, ("Water", "Poison"), 440, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "shuckle",
        Rarity.UNCOMMON,
        (_sp(213, "shuckle", "Shuckle", 2, ("Bug", "Rock"), 505, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "heracross",
        Rarity.UNCOMMON,
        (_sp(214, "heracross", "Heracross", 2, ("Bug", "Fighting"), 500, Rarity.RARE, 0),),
    ),
    EvolutionLine(
        "sneasel",
        Rarity.UNCOMMON,
        (_sp(215, "sneasel", "Sneasel", 2, ("Dark", "Ice"), 430, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "mantine",
        Rarity.UNCOMMON,
        (_sp(226, "mantine", "Mantine", 2, ("Water", "Flying"), 485, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "skarmory",
        Rarity.UNCOMMON,
        (_sp(227, "skarmory", "Skarmory", 2, ("Steel", "Flying"), 465, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "stantler",
        Rarity.UNCOMMON,
        (_sp(234, "stantler", "Stantler", 2, ("Normal",), 465, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "smeargle",
        Rarity.UNCOMMON,
        (_sp(235, "smeargle", "Smeargle", 2, ("Normal",), 250, Rarity.UNCOMMON, 0),),
    ),
    EvolutionLine(
        "miltank",
        Rarity.UNCOMMON,
        (_sp(241, "miltank", "Miltank", 2, ("Normal",), 490, Rarity.RARE, 0),),
    ),
    # =====================================================================
    # PSEUDO-LEGENDARY POOL (600+ commits)
    # =====================================================================
    EvolutionLine(
        "dratini",
        Rarity.PSEUDO,
        (
            _sp(147, "dratini", "Dratini", 1, ("Dragon",), 300, Rarity.UNCOMMON, 0),
            _sp(148, "dragonair", "Dragonair", 1, ("Dragon",), 420, Rarity.RARE, 950),
            _sp(149, "dragonite", "Dragonite", 1, ("Dragon", "Flying"), 600, Rarity.PSEUDO, 1450),
        ),
    ),
    EvolutionLine(
        "larvitar",
        Rarity.PSEUDO,
        (
            _sp(246, "larvitar", "Larvitar", 2, ("Rock", "Ground"), 300, Rarity.UNCOMMON, 0),
            _sp(247, "pupitar", "Pupitar", 2, ("Rock", "Ground"), 410, Rarity.RARE, 950),
            _sp(248, "tyranitar", "Tyranitar", 2, ("Rock", "Dark"), 600, Rarity.PSEUDO, 1450),
        ),
    ),
    # =====================================================================
    # LEGENDARY POOL (1,400+ commits)
    # =====================================================================
    EvolutionLine(
        "articuno",
        Rarity.LEGENDARY,
        (_sp(144, "articuno", "Articuno", 1, ("Ice", "Flying"), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "zapdos",
        Rarity.LEGENDARY,
        (_sp(145, "zapdos", "Zapdos", 1, ("Electric", "Flying"), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "moltres",
        Rarity.LEGENDARY,
        (_sp(146, "moltres", "Moltres", 1, ("Fire", "Flying"), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "raikou",
        Rarity.LEGENDARY,
        (_sp(243, "raikou", "Raikou", 2, ("Electric",), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "entei",
        Rarity.LEGENDARY,
        (_sp(244, "entei", "Entei", 2, ("Fire",), 580, Rarity.LEGENDARY, 0),),
    ),
    EvolutionLine(
        "suicune",
        Rarity.LEGENDARY,
        (_sp(245, "suicune", "Suicune", 2, ("Water",), 580, Rarity.LEGENDARY, 0),),
    ),
    # =====================================================================
    # MYTHIC / BOX LEGENDARY POOL (2,200+ commits)
    # =====================================================================
    EvolutionLine(
        "mewtwo",
        Rarity.MYTHIC,
        (_sp(150, "mewtwo", "Mewtwo", 1, ("Psychic",), 680, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "mew",
        Rarity.MYTHIC,
        (_sp(151, "mew", "Mew", 1, ("Psychic",), 600, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "lugia",
        Rarity.MYTHIC,
        (_sp(249, "lugia", "Lugia", 2, ("Psychic", "Flying"), 680, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "ho-oh",
        Rarity.MYTHIC,
        (_sp(250, "ho-oh", "Ho-Oh", 2, ("Fire", "Flying"), 680, Rarity.MYTHIC, 0),),
    ),
    EvolutionLine(
        "celebi",
        Rarity.MYTHIC,
        (_sp(251, "celebi", "Celebi", 2, ("Psychic", "Grass"), 600, Rarity.MYTHIC, 0),),
    ),
)


def all_species() -> Tuple[Species, ...]:
    """Return every unique species in the catalog sorted by National Pokédex number (#001–#251)."""
    by_id: Dict[int, Species] = {}
    for fam in BRANCHED_FAMILIES:
        for sp in fam.prefix_stages:
            by_id[sp.dex_id] = sp
        for sp in fam.branches.values():
            by_id[sp.dex_id] = sp
    for line in LINEAR_LINES:
        for sp in line.stages:
            by_id[sp.dex_id] = sp
    return tuple(by_id[k] for k in sorted(by_id))


def build_catalog(
    branch_choices: Optional[Mapping[str, str]] = None,
    generations: Sequence[int] = (1, 2),
) -> Tuple[EvolutionLine, ...]:
    """Return resolved evolution lines for a trainer, filtered to the requested generations."""
    gen_set = set(generations)
    choices = branch_choices or {}
    resolved: List[EvolutionLine] = []

    for fam in BRANCHED_FAMILIES:
        chosen_key = choices.get(fam.line_id)
        if chosen_key and chosen_key in fam.branches and fam.branches[chosen_key].gen in gen_set:
            line = fam.resolve(chosen_key)
        else:
            # Pick first branch matching the requested generation set if default isn't in gen_set
            default_sp = fam.branches[fam.default_branch]
            if default_sp.gen in gen_set:
                line = fam.resolve(fam.default_branch)
            else:
                alt = next((k for k, v in fam.branches.items() if v.gen in gen_set), fam.default_branch)
                line = fam.resolve(alt)
        stages = tuple(s for s in line.stages if s.gen in gen_set)
        if stages:
            resolved.append(EvolutionLine(line.line_id, line.unlock_tier, stages))

    for line in LINEAR_LINES:
        stages = tuple(s for s in line.stages if s.gen in gen_set)
        if stages:
            resolved.append(EvolutionLine(line.line_id, line.unlock_tier, stages))

    return tuple(resolved)


def catalog_for_eevee(eevee_branch: str = "umbreon", generations: Sequence[int] = (1, 2)) -> Tuple[EvolutionLine, ...]:
    """Backwards-compatible helper resolving the catalog with an explicit Eevee branch."""
    return build_catalog(branch_choices={"eevee": eevee_branch}, generations=generations)


def normalize_slug(raw: str) -> str:
    return (
        raw.strip()
        .lower()
        .replace("'", "")
        .replace(".", "")
        .replace("♀", "-f")
        .replace("♂", "-m")
        .replace(" ", "-")
        .replace("_", "-")
    )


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

# PokéParty Pokédex (Gen 1 & Gen 2)

<!-- Auto-generated from src/pokeparty/pokedex.py via `python3 -m pokeparty --export-pokedex POKEDEX.md` -->

Complete reference of all **251 Pokémon** across **129 evolution families** (**Gen 1:** 151 · **Gen 2:** 100 · **5 branched families**).

## Rarity Tiers & Catch Cadence

You start with **1 partner** at your first commit (`1+`), then catch **1 new Pokémon every `25` contributions** (with no cap until you've collected all 129 Gen 1–2 families). Higher 12-month contribution totals open rarer pools, and your first catch past each tier threshold guarantees a Pokémon from that tier:

| Tier | Pool Unlocks At | Party Power Bonus |
|---|---|---|
| **Common** | `0+` commits | `+0` |
| **Uncommon** | `250+` commits | `+45` |
| **Pseudo-Legendary** | `600+` commits | `+190` |
| **Legendary** | `1,600+` commits | `+270` |
| **Mythic** | `2,500+` commits | `+360` |

## Branched Evolution Families

Branched families resolve deterministically from your GitHub username, or follow your explicit `starter` / `party` preference:

| Family | Pool Tier | Base Path | Branches (Evolution Threshold) |
|---|---|---|---|
| `eevee` | Common | Eevee | **Vaporeon** (`180`) / **Jolteon** (`180`) / **Flareon** (`180`) / **Espeon** (`180`) / **Umbreon** (`180`) |
| `oddish` | Common | Oddish → Gloom (`240`) | **Vileplume** (`540`) / **Bellossom** (`540`) |
| `poliwag` | Common | Poliwag → Poliwhirl (`260`) | **Poliwrath** (`620`) / **Politoed** (`620`) |
| `slowpoke` | Common | Slowpoke | **Slowbro** (`520`) / **Slowking** (`560`) |
| `tyrogue` | Uncommon | Tyrogue | **Hitmonlee** (`480`) / **Hitmonchan** (`480`) / **Hitmontop** (`480`) |

## Evolution Families by Encounter Pool

### Mythic Pool (`2,500+` commits · 5 families)

| Family | Evolution Chain | Final BST |
|---|---|---|
| `mewtwo` | Mewtwo | `680` |
| `mew` | Mew | `600` |
| `lugia` | Lugia | `680` |
| `ho-oh` | Ho-Oh | `680` |
| `celebi` | Celebi | `600` |

### Legendary Pool (`1,600+` commits · 6 families)

| Family | Evolution Chain | Final BST |
|---|---|---|
| `articuno` | Articuno | `580` |
| `zapdos` | Zapdos | `580` |
| `moltres` | Moltres | `580` |
| `raikou` | Raikou | `580` |
| `entei` | Entei | `580` |
| `suicune` | Suicune | `580` |

### Pseudo-Legendary Pool (`600+` commits · 2 families)

| Family | Evolution Chain | Final BST |
|---|---|---|
| `dratini` | Dratini → Dragonair (`950`) → Dragonite (`1,450`) | `600` |
| `larvitar` | Larvitar → Pupitar (`950`) → Tyranitar (`1,450`) | `600` |

### Uncommon Pool (`250+` commits · 34 families)

| Family | Evolution Chain | Final BST |
|---|---|---|
| `tyrogue` | Tyrogue → Hitmonlee (`480`) / Hitmonchan (`480`) / Hitmontop (`480`) | `455` |
| `onix` | Onix → Steelix (`820`) | `510` |
| `lickitung` | Lickitung | `385` |
| `chansey` | Chansey → Blissey (`820`) | `540` |
| `tangela` | Tangela | `435` |
| `kangaskhan` | Kangaskhan | `490` |
| `mr-mime` | Mr. Mime | `460` |
| `scyther` | Scyther → Scizor (`900`) | `500` |
| `smoochum` | Smoochum → Jynx (`460`) | `455` |
| `elekid` | Elekid → Electabuzz (`540`) | `490` |
| `magby` | Magby → Magmar (`540`) | `495` |
| `pinsir` | Pinsir | `500` |
| `tauros` | Tauros | `490` |
| `lapras` | Lapras | `535` |
| `ditto` | Ditto | `288` |
| `porygon` | Porygon → Porygon2 (`850`) | `515` |
| `omanyte` | Omanyte → Omastar (`560`) | `495` |
| `kabuto` | Kabuto → Kabutops (`560`) | `495` |
| `aerodactyl` | Aerodactyl | `515` |
| `snorlax` | Snorlax | `540` |
| `sudowoodo` | Sudowoodo | `410` |
| `misdreavus` | Misdreavus | `435` |
| `wobbuffet` | Wobbuffet | `405` |
| `girafarig` | Girafarig | `455` |
| `gligar` | Gligar | `430` |
| `qwilfish` | Qwilfish | `440` |
| `shuckle` | Shuckle | `505` |
| `heracross` | Heracross | `500` |
| `sneasel` | Sneasel | `430` |
| `mantine` | Mantine | `485` |
| `skarmory` | Skarmory | `465` |
| `stantler` | Stantler | `465` |
| `smeargle` | Smeargle | `250` |
| `miltank` | Miltank | `490` |

### Common Pool (`0+` commits · 82 families)

| Family | Evolution Chain | Final BST |
|---|---|---|
| `eevee` | Eevee → Vaporeon (`180`) / Jolteon (`180`) / Flareon (`180`) / Espeon (`180`) / Umbreon (`180`) | `525` |
| `oddish` | Oddish → Gloom → Vileplume (`540`) / Bellossom (`540`) | `490` |
| `poliwag` | Poliwag → Poliwhirl → Poliwrath (`620`) / Politoed (`620`) | `510` |
| `slowpoke` | Slowpoke → Slowbro (`520`) / Slowking (`560`) | `490` |
| `bulbasaur` | Bulbasaur → Ivysaur (`260`) → Venusaur (`650`) | `525` |
| `charmander` | Charmander → Charmeleon (`260`) → Charizard (`650`) | `534` |
| `squirtle` | Squirtle → Wartortle (`260`) → Blastoise (`650`) | `530` |
| `caterpie` | Caterpie → Metapod (`60`) → Butterfree (`180`) | `395` |
| `weedle` | Weedle → Kakuna (`60`) → Beedrill (`180`) | `395` |
| `pidgey` | Pidgey → Pidgeotto (`180`) → Pidgeot (`480`) | `479` |
| `rattata` | Rattata → Raticate (`240`) | `413` |
| `spearow` | Spearow → Fearow (`260`) | `442` |
| `ekans` | Ekans → Arbok (`280`) | `448` |
| `pikachu` | Pichu → Pikachu (`90`) → Raichu (`520`) | `485` |
| `sandshrew` | Sandshrew → Sandslash (`300`) | `450` |
| `nidoran-f` | Nidoran♀ → Nidorina (`250`) → Nidoqueen (`640`) | `505` |
| `nidoran-m` | Nidoran♂ → Nidorino (`250`) → Nidoking (`640`) | `505` |
| `cleffa` | Cleffa → Clefairy (`120`) → Clefable (`500`) | `483` |
| `vulpix` | Vulpix → Ninetales (`520`) | `505` |
| `igglybuff` | Igglybuff → Jigglypuff (`110`) → Wigglytuff (`420`) | `435` |
| `zubat` | Zubat → Golbat (`260`) → Crobat (`660`) | `535` |
| `paras` | Paras → Parasect (`260`) | `405` |
| `venonat` | Venonat → Venomoth (`320`) | `450` |
| `diglett` | Diglett → Dugtrio (`280`) | `425` |
| `meowth` | Meowth → Persian (`300`) | `440` |
| `psyduck` | Psyduck → Golduck (`500`) | `500` |
| `mankey` | Mankey → Primeape (`320`) | `455` |
| `growlithe` | Growlithe → Arcanine (`620`) | `555` |
| `abra` | Abra → Kadabra (`300`) → Alakazam (`760`) | `500` |
| `machop` | Machop → Machoke (`280`) → Machamp (`700`) | `505` |
| `bellsprout` | Bellsprout → Weepinbell (`240`) → Victreebel (`540`) | `490` |
| `tentacool` | Tentacool → Tentacruel (`540`) | `515` |
| `geodude` | Geodude → Graveler (`260`) → Golem (`600`) | `495` |
| `ponyta` | Ponyta → Rapidash (`520`) | `500` |
| `magnemite` | Magnemite → Magneton (`360`) | `465` |
| `farfetchd` | Farfetch'd | `377` |
| `doduo` | Doduo → Dodrio (`360`) | `470` |
| `seel` | Seel → Dewgong (`380`) | `475` |
| `grimer` | Grimer → Muk (`500`) | `500` |
| `shellder` | Shellder → Cloyster (`560`) | `525` |
| `gastly` | Gastly → Haunter (`300`) → Gengar (`760`) | `500` |
| `drowzee` | Drowzee → Hypno (`360`) | `483` |
| `krabby` | Krabby → Kingler (`360`) | `475` |
| `voltorb` | Voltorb → Electrode (`380`) | `490` |
| `exeggcute` | Exeggcute → Exeggutor (`560`) | `530` |
| `cubone` | Cubone → Marowak (`300`) | `425` |
| `koffing` | Koffing → Weezing (`400`) | `490` |
| `rhyhorn` | Rhyhorn → Rhydon (`520`) | `485` |
| `horsea` | Horsea → Seadra (`320`) → Kingdra (`820`) | `540` |
| `goldeen` | Goldeen → Seaking (`320`) | `450` |
| `staryu` | Staryu → Starmie (`560`) | `520` |
| `magikarp` | Magikarp → Gyarados (`600`) | `540` |
| `chikorita` | Chikorita → Bayleef (`260`) → Meganium (`650`) | `525` |
| `cyndaquil` | Cyndaquil → Quilava (`260`) → Typhlosion (`650`) | `534` |
| `totodile` | Totodile → Croconaw (`260`) → Feraligatr (`650`) | `530` |
| `sentret` | Sentret → Furret (`220`) | `415` |
| `hoothoot` | Hoothoot → Noctowl (`280`) | `452` |
| `ledyba` | Ledyba → Ledian (`220`) | `390` |
| `spinarak` | Spinarak → Ariados (`240`) | `400` |
| `chinchou` | Chinchou → Lanturn (`340`) | `460` |
| `togepi` | Togepi → Togetic (`320`) | `405` |
| `natu` | Natu → Xatu (`340`) | `470` |
| `mareep` | Mareep → Flaaffy (`240`) → Ampharos (`600`) | `510` |
| `marill` | Marill → Azumarill (`280`) | `420` |
| `hoppip` | Hoppip → Skiploom (`160`) → Jumpluff (`360`) | `460` |
| `aipom` | Aipom | `360` |
| `sunkern` | Sunkern → Sunflora (`240`) | `425` |
| `yanma` | Yanma | `390` |
| `wooper` | Wooper → Quagsire (`300`) | `430` |
| `murkrow` | Murkrow | `405` |
| `unown` | Unown | `336` |
| `pineco` | Pineco → Forretress (`360`) | `465` |
| `dunsparce` | Dunsparce | `415` |
| `snubbull` | Snubbull → Granbull (`320`) | `450` |
| `teddiursa` | Teddiursa → Ursaring (`520`) | `500` |
| `slugma` | Slugma → Magcargo (`340`) | `430` |
| `swinub` | Swinub → Piloswine (`360`) | `450` |
| `corsola` | Corsola | `410` |
| `remoraid` | Remoraid → Octillery (`360`) | `480` |
| `delibird` | Delibird | `330` |
| `houndour` | Houndour → Houndoom (`560`) | `500` |
| `phanpy` | Phanpy → Donphan (`520`) | `500` |

## Full National Pokédex Index (#001–#251)

| # | Pokémon | Gen | Types | BST | Rarity | Encounter Pool | Evo Threshold |
|---|---|---|---|---|---|---|---|
| `#001` | **Bulbasaur** | 1 | Grass / Poison | `318` | Common | Common (`0+`) | Base |
| `#002` | **Ivysaur** | 1 | Grass / Poison | `405` | Uncommon | Common (`0+`) | `260` |
| `#003` | **Venusaur** | 1 | Grass / Poison | `525` | Rare | Common (`0+`) | `650` |
| `#004` | **Charmander** | 1 | Fire | `309` | Common | Common (`0+`) | Base |
| `#005` | **Charmeleon** | 1 | Fire | `405` | Uncommon | Common (`0+`) | `260` |
| `#006` | **Charizard** | 1 | Fire / Flying | `534` | Rare | Common (`0+`) | `650` |
| `#007` | **Squirtle** | 1 | Water | `314` | Common | Common (`0+`) | Base |
| `#008` | **Wartortle** | 1 | Water | `405` | Uncommon | Common (`0+`) | `260` |
| `#009` | **Blastoise** | 1 | Water | `530` | Rare | Common (`0+`) | `650` |
| `#010` | **Caterpie** | 1 | Bug | `195` | Common | Common (`0+`) | Base |
| `#011` | **Metapod** | 1 | Bug | `205` | Common | Common (`0+`) | `60` |
| `#012` | **Butterfree** | 1 | Bug / Flying | `395` | Uncommon | Common (`0+`) | `180` |
| `#013` | **Weedle** | 1 | Bug / Poison | `195` | Common | Common (`0+`) | Base |
| `#014` | **Kakuna** | 1 | Bug / Poison | `205` | Common | Common (`0+`) | `60` |
| `#015` | **Beedrill** | 1 | Bug / Poison | `395` | Uncommon | Common (`0+`) | `180` |
| `#016` | **Pidgey** | 1 | Normal / Flying | `251` | Common | Common (`0+`) | Base |
| `#017` | **Pidgeotto** | 1 | Normal / Flying | `349` | Common | Common (`0+`) | `180` |
| `#018` | **Pidgeot** | 1 | Normal / Flying | `479` | Rare | Common (`0+`) | `480` |
| `#019` | **Rattata** | 1 | Normal | `253` | Common | Common (`0+`) | Base |
| `#020` | **Raticate** | 1 | Normal | `413` | Uncommon | Common (`0+`) | `240` |
| `#021` | **Spearow** | 1 | Normal / Flying | `262` | Common | Common (`0+`) | Base |
| `#022` | **Fearow** | 1 | Normal / Flying | `442` | Uncommon | Common (`0+`) | `260` |
| `#023` | **Ekans** | 1 | Poison | `288` | Common | Common (`0+`) | Base |
| `#024` | **Arbok** | 1 | Poison | `448` | Uncommon | Common (`0+`) | `280` |
| `#025` | **Pikachu** | 1 | Electric | `320` | Common | Common (`0+`) | `90` |
| `#026` | **Raichu** | 1 | Electric | `485` | Rare | Common (`0+`) | `520` |
| `#027` | **Sandshrew** | 1 | Ground | `300` | Common | Common (`0+`) | Base |
| `#028` | **Sandslash** | 1 | Ground | `450` | Uncommon | Common (`0+`) | `300` |
| `#029` | **Nidoran♀** | 1 | Poison | `275` | Common | Common (`0+`) | Base |
| `#030` | **Nidorina** | 1 | Poison | `365` | Uncommon | Common (`0+`) | `250` |
| `#031` | **Nidoqueen** | 1 | Poison / Ground | `505` | Rare | Common (`0+`) | `640` |
| `#032` | **Nidoran♂** | 1 | Poison | `273` | Common | Common (`0+`) | Base |
| `#033` | **Nidorino** | 1 | Poison | `365` | Uncommon | Common (`0+`) | `250` |
| `#034` | **Nidoking** | 1 | Poison / Ground | `505` | Rare | Common (`0+`) | `640` |
| `#035` | **Clefairy** | 1 | Normal | `323` | Common | Common (`0+`) | `120` |
| `#036` | **Clefable** | 1 | Normal | `483` | Rare | Common (`0+`) | `500` |
| `#037` | **Vulpix** | 1 | Fire | `299` | Common | Common (`0+`) | Base |
| `#038` | **Ninetales** | 1 | Fire | `505` | Rare | Common (`0+`) | `520` |
| `#039` | **Jigglypuff** | 1 | Normal | `270` | Common | Common (`0+`) | `110` |
| `#040` | **Wigglytuff** | 1 | Normal | `435` | Uncommon | Common (`0+`) | `420` |
| `#041` | **Zubat** | 1 | Poison / Flying | `245` | Common | Common (`0+`) | Base |
| `#042` | **Golbat** | 1 | Poison / Flying | `455` | Uncommon | Common (`0+`) | `260` |
| `#043` | **Oddish** | 1 | Grass / Poison | `320` | Common | Common (`0+`) | Base |
| `#044` | **Gloom** | 1 | Grass / Poison | `395` | Uncommon | Common (`0+`) | `240` |
| `#045` | **Vileplume** | 1 | Grass / Poison | `490` | Rare | Common (`0+`) | `540` |
| `#046` | **Paras** | 1 | Bug / Grass | `285` | Common | Common (`0+`) | Base |
| `#047` | **Parasect** | 1 | Bug / Grass | `405` | Uncommon | Common (`0+`) | `260` |
| `#048` | **Venonat** | 1 | Bug / Poison | `305` | Common | Common (`0+`) | Base |
| `#049` | **Venomoth** | 1 | Bug / Poison | `450` | Uncommon | Common (`0+`) | `320` |
| `#050` | **Diglett** | 1 | Ground | `265` | Common | Common (`0+`) | Base |
| `#051` | **Dugtrio** | 1 | Ground | `425` | Uncommon | Common (`0+`) | `280` |
| `#052` | **Meowth** | 1 | Normal | `290` | Common | Common (`0+`) | Base |
| `#053` | **Persian** | 1 | Normal | `440` | Uncommon | Common (`0+`) | `300` |
| `#054` | **Psyduck** | 1 | Water | `320` | Common | Common (`0+`) | Base |
| `#055` | **Golduck** | 1 | Water | `500` | Rare | Common (`0+`) | `500` |
| `#056` | **Mankey** | 1 | Fighting | `305` | Common | Common (`0+`) | Base |
| `#057` | **Primeape** | 1 | Fighting | `455` | Uncommon | Common (`0+`) | `320` |
| `#058` | **Growlithe** | 1 | Fire | `350` | Common | Common (`0+`) | Base |
| `#059` | **Arcanine** | 1 | Fire | `555` | Rare | Common (`0+`) | `620` |
| `#060` | **Poliwag** | 1 | Water | `300` | Common | Common (`0+`) | Base |
| `#061` | **Poliwhirl** | 1 | Water | `385` | Uncommon | Common (`0+`) | `260` |
| `#062` | **Poliwrath** | 1 | Water / Fighting | `510` | Rare | Common (`0+`) | `620` |
| `#063` | **Abra** | 1 | Psychic | `310` | Common | Common (`0+`) | Base |
| `#064` | **Kadabra** | 1 | Psychic | `400` | Uncommon | Common (`0+`) | `300` |
| `#065` | **Alakazam** | 1 | Psychic | `500` | Rare | Common (`0+`) | `760` |
| `#066` | **Machop** | 1 | Fighting | `305` | Common | Common (`0+`) | Base |
| `#067` | **Machoke** | 1 | Fighting | `405` | Uncommon | Common (`0+`) | `280` |
| `#068` | **Machamp** | 1 | Fighting | `505` | Rare | Common (`0+`) | `700` |
| `#069` | **Bellsprout** | 1 | Grass / Poison | `300` | Common | Common (`0+`) | Base |
| `#070` | **Weepinbell** | 1 | Grass / Poison | `390` | Uncommon | Common (`0+`) | `240` |
| `#071` | **Victreebel** | 1 | Grass / Poison | `490` | Rare | Common (`0+`) | `540` |
| `#072` | **Tentacool** | 1 | Water / Poison | `335` | Common | Common (`0+`) | Base |
| `#073` | **Tentacruel** | 1 | Water / Poison | `515` | Rare | Common (`0+`) | `540` |
| `#074` | **Geodude** | 1 | Rock / Ground | `300` | Common | Common (`0+`) | Base |
| `#075` | **Graveler** | 1 | Rock / Ground | `390` | Uncommon | Common (`0+`) | `260` |
| `#076` | **Golem** | 1 | Rock / Ground | `495` | Rare | Common (`0+`) | `600` |
| `#077` | **Ponyta** | 1 | Fire | `410` | Common | Common (`0+`) | Base |
| `#078` | **Rapidash** | 1 | Fire | `500` | Rare | Common (`0+`) | `520` |
| `#079` | **Slowpoke** | 1 | Water / Psychic | `315` | Common | Common (`0+`) | Base |
| `#080` | **Slowbro** | 1 | Water / Psychic | `490` | Rare | Common (`0+`) | `520` |
| `#081` | **Magnemite** | 1 | Electric / Steel | `325` | Common | Common (`0+`) | Base |
| `#082` | **Magneton** | 1 | Electric / Steel | `465` | Uncommon | Common (`0+`) | `360` |
| `#083` | **Farfetch'd** | 1 | Normal / Flying | `377` | Common | Common (`0+`) | Base |
| `#084` | **Doduo** | 1 | Normal / Flying | `310` | Common | Common (`0+`) | Base |
| `#085` | **Dodrio** | 1 | Normal / Flying | `470` | Uncommon | Common (`0+`) | `360` |
| `#086` | **Seel** | 1 | Water | `325` | Common | Common (`0+`) | Base |
| `#087` | **Dewgong** | 1 | Water / Ice | `475` | Uncommon | Common (`0+`) | `380` |
| `#088` | **Grimer** | 1 | Poison | `325` | Common | Common (`0+`) | Base |
| `#089` | **Muk** | 1 | Poison | `500` | Rare | Common (`0+`) | `500` |
| `#090` | **Shellder** | 1 | Water | `305` | Common | Common (`0+`) | Base |
| `#091` | **Cloyster** | 1 | Water / Ice | `525` | Rare | Common (`0+`) | `560` |
| `#092` | **Gastly** | 1 | Ghost / Poison | `310` | Common | Common (`0+`) | Base |
| `#093` | **Haunter** | 1 | Ghost / Poison | `405` | Uncommon | Common (`0+`) | `300` |
| `#094` | **Gengar** | 1 | Ghost / Poison | `500` | Rare | Common (`0+`) | `760` |
| `#095` | **Onix** | 1 | Rock / Ground | `385` | Uncommon | Uncommon (`250+`) | Base |
| `#096` | **Drowzee** | 1 | Psychic | `328` | Common | Common (`0+`) | Base |
| `#097` | **Hypno** | 1 | Psychic | `483` | Uncommon | Common (`0+`) | `360` |
| `#098` | **Krabby** | 1 | Water | `325` | Common | Common (`0+`) | Base |
| `#099` | **Kingler** | 1 | Water | `475` | Uncommon | Common (`0+`) | `360` |
| `#100` | **Voltorb** | 1 | Electric | `330` | Common | Common (`0+`) | Base |
| `#101` | **Electrode** | 1 | Electric | `490` | Uncommon | Common (`0+`) | `380` |
| `#102` | **Exeggcute** | 1 | Grass / Psychic | `325` | Common | Common (`0+`) | Base |
| `#103` | **Exeggutor** | 1 | Grass / Psychic | `530` | Rare | Common (`0+`) | `560` |
| `#104` | **Cubone** | 1 | Ground | `320` | Common | Common (`0+`) | Base |
| `#105` | **Marowak** | 1 | Ground | `425` | Uncommon | Common (`0+`) | `300` |
| `#106` | **Hitmonlee** | 1 | Fighting | `455` | Rare | Uncommon (`250+`) | `480` |
| `#107` | **Hitmonchan** | 1 | Fighting | `455` | Rare | Uncommon (`250+`) | `480` |
| `#108` | **Lickitung** | 1 | Normal | `385` | Uncommon | Uncommon (`250+`) | Base |
| `#109` | **Koffing** | 1 | Poison | `340` | Common | Common (`0+`) | Base |
| `#110` | **Weezing** | 1 | Poison | `490` | Uncommon | Common (`0+`) | `400` |
| `#111` | **Rhyhorn** | 1 | Ground / Rock | `345` | Common | Common (`0+`) | Base |
| `#112` | **Rhydon** | 1 | Ground / Rock | `485` | Rare | Common (`0+`) | `520` |
| `#113` | **Chansey** | 1 | Normal | `450` | Uncommon | Uncommon (`250+`) | Base |
| `#114` | **Tangela** | 1 | Grass | `435` | Uncommon | Uncommon (`250+`) | Base |
| `#115` | **Kangaskhan** | 1 | Normal | `490` | Rare | Uncommon (`250+`) | Base |
| `#116` | **Horsea** | 1 | Water | `295` | Common | Common (`0+`) | Base |
| `#117` | **Seadra** | 1 | Water | `440` | Uncommon | Common (`0+`) | `320` |
| `#118` | **Goldeen** | 1 | Water | `320` | Common | Common (`0+`) | Base |
| `#119` | **Seaking** | 1 | Water | `450` | Uncommon | Common (`0+`) | `320` |
| `#120` | **Staryu** | 1 | Water | `340` | Common | Common (`0+`) | Base |
| `#121` | **Starmie** | 1 | Water / Psychic | `520` | Rare | Common (`0+`) | `560` |
| `#122` | **Mr. Mime** | 1 | Psychic | `460` | Uncommon | Uncommon (`250+`) | Base |
| `#123` | **Scyther** | 1 | Bug / Flying | `500` | Uncommon | Uncommon (`250+`) | Base |
| `#124` | **Jynx** | 1 | Ice / Psychic | `455` | Uncommon | Uncommon (`250+`) | `460` |
| `#125` | **Electabuzz** | 1 | Electric | `490` | Rare | Uncommon (`250+`) | `540` |
| `#126` | **Magmar** | 1 | Fire | `495` | Rare | Uncommon (`250+`) | `540` |
| `#127` | **Pinsir** | 1 | Bug | `500` | Rare | Uncommon (`250+`) | Base |
| `#128` | **Tauros** | 1 | Normal | `490` | Rare | Uncommon (`250+`) | Base |
| `#129` | **Magikarp** | 1 | Water | `200` | Common | Common (`0+`) | Base |
| `#130` | **Gyarados** | 1 | Water / Flying | `540` | Rare | Common (`0+`) | `600` |
| `#131` | **Lapras** | 1 | Water / Ice | `535` | Rare | Uncommon (`250+`) | Base |
| `#132` | **Ditto** | 1 | Normal | `288` | Uncommon | Uncommon (`250+`) | Base |
| `#133` | **Eevee** | 1 | Normal | `325` | Common | Common (`0+`) | Base |
| `#134` | **Vaporeon** | 1 | Water | `525` | Rare | Common (`0+`) | `180` |
| `#135` | **Jolteon** | 1 | Electric | `525` | Rare | Common (`0+`) | `180` |
| `#136` | **Flareon** | 1 | Fire | `525` | Rare | Common (`0+`) | `180` |
| `#137` | **Porygon** | 1 | Normal | `395` | Uncommon | Uncommon (`250+`) | Base |
| `#138` | **Omanyte** | 1 | Rock / Water | `355` | Uncommon | Uncommon (`250+`) | Base |
| `#139` | **Omastar** | 1 | Rock / Water | `495` | Rare | Uncommon (`250+`) | `560` |
| `#140` | **Kabuto** | 1 | Rock / Water | `355` | Uncommon | Uncommon (`250+`) | Base |
| `#141` | **Kabutops** | 1 | Rock / Water | `495` | Rare | Uncommon (`250+`) | `560` |
| `#142` | **Aerodactyl** | 1 | Rock / Flying | `515` | Rare | Uncommon (`250+`) | Base |
| `#143` | **Snorlax** | 1 | Normal | `540` | Rare | Uncommon (`250+`) | Base |
| `#144` | **Articuno** | 1 | Ice / Flying | `580` | Legendary | Legendary (`1,600+`) | Base |
| `#145` | **Zapdos** | 1 | Electric / Flying | `580` | Legendary | Legendary (`1,600+`) | Base |
| `#146` | **Moltres** | 1 | Fire / Flying | `580` | Legendary | Legendary (`1,600+`) | Base |
| `#147` | **Dratini** | 1 | Dragon | `300` | Uncommon | Pseudo-Legendary (`600+`) | Base |
| `#148` | **Dragonair** | 1 | Dragon | `420` | Rare | Pseudo-Legendary (`600+`) | `950` |
| `#149` | **Dragonite** | 1 | Dragon / Flying | `600` | Pseudo-Legendary | Pseudo-Legendary (`600+`) | `1,450` |
| `#150` | **Mewtwo** | 1 | Psychic | `680` | Mythic | Mythic (`2,500+`) | Base |
| `#151` | **Mew** | 1 | Psychic | `600` | Mythic | Mythic (`2,500+`) | Base |
| `#152` | **Chikorita** | 2 | Grass | `318` | Common | Common (`0+`) | Base |
| `#153` | **Bayleef** | 2 | Grass | `405` | Uncommon | Common (`0+`) | `260` |
| `#154` | **Meganium** | 2 | Grass | `525` | Rare | Common (`0+`) | `650` |
| `#155` | **Cyndaquil** | 2 | Fire | `309` | Common | Common (`0+`) | Base |
| `#156` | **Quilava** | 2 | Fire | `405` | Uncommon | Common (`0+`) | `260` |
| `#157` | **Typhlosion** | 2 | Fire | `534` | Rare | Common (`0+`) | `650` |
| `#158` | **Totodile** | 2 | Water | `314` | Common | Common (`0+`) | Base |
| `#159` | **Croconaw** | 2 | Water | `405` | Uncommon | Common (`0+`) | `260` |
| `#160` | **Feraligatr** | 2 | Water | `530` | Rare | Common (`0+`) | `650` |
| `#161` | **Sentret** | 2 | Normal | `215` | Common | Common (`0+`) | Base |
| `#162` | **Furret** | 2 | Normal | `415` | Uncommon | Common (`0+`) | `220` |
| `#163` | **Hoothoot** | 2 | Normal / Flying | `262` | Common | Common (`0+`) | Base |
| `#164` | **Noctowl** | 2 | Normal / Flying | `452` | Uncommon | Common (`0+`) | `280` |
| `#165` | **Ledyba** | 2 | Bug / Flying | `265` | Common | Common (`0+`) | Base |
| `#166` | **Ledian** | 2 | Bug / Flying | `390` | Uncommon | Common (`0+`) | `220` |
| `#167` | **Spinarak** | 2 | Bug / Poison | `250` | Common | Common (`0+`) | Base |
| `#168` | **Ariados** | 2 | Bug / Poison | `400` | Uncommon | Common (`0+`) | `240` |
| `#169` | **Crobat** | 2 | Poison / Flying | `535` | Rare | Common (`0+`) | `660` |
| `#170` | **Chinchou** | 2 | Water / Electric | `330` | Common | Common (`0+`) | Base |
| `#171` | **Lanturn** | 2 | Water / Electric | `460` | Uncommon | Common (`0+`) | `340` |
| `#172` | **Pichu** | 2 | Electric | `205` | Common | Common (`0+`) | Base |
| `#173` | **Cleffa** | 2 | Normal | `218` | Common | Common (`0+`) | Base |
| `#174` | **Igglybuff** | 2 | Normal | `210` | Common | Common (`0+`) | Base |
| `#175` | **Togepi** | 2 | Normal | `245` | Common | Common (`0+`) | Base |
| `#176` | **Togetic** | 2 | Normal / Flying | `405` | Uncommon | Common (`0+`) | `320` |
| `#177` | **Natu** | 2 | Psychic / Flying | `320` | Common | Common (`0+`) | Base |
| `#178` | **Xatu** | 2 | Psychic / Flying | `470` | Uncommon | Common (`0+`) | `340` |
| `#179` | **Mareep** | 2 | Electric | `280` | Common | Common (`0+`) | Base |
| `#180` | **Flaaffy** | 2 | Electric | `365` | Uncommon | Common (`0+`) | `240` |
| `#181` | **Ampharos** | 2 | Electric | `510` | Rare | Common (`0+`) | `600` |
| `#182` | **Bellossom** | 2 | Grass | `490` | Rare | Common (`0+`) | `540` |
| `#183` | **Marill** | 2 | Water | `250` | Common | Common (`0+`) | Base |
| `#184` | **Azumarill** | 2 | Water | `420` | Uncommon | Common (`0+`) | `280` |
| `#185` | **Sudowoodo** | 2 | Rock | `410` | Uncommon | Uncommon (`250+`) | Base |
| `#186` | **Politoed** | 2 | Water | `500` | Rare | Common (`0+`) | `620` |
| `#187` | **Hoppip** | 2 | Grass / Flying | `250` | Common | Common (`0+`) | Base |
| `#188` | **Skiploom** | 2 | Grass / Flying | `340` | Common | Common (`0+`) | `160` |
| `#189` | **Jumpluff** | 2 | Grass / Flying | `460` | Uncommon | Common (`0+`) | `360` |
| `#190` | **Aipom** | 2 | Normal | `360` | Common | Common (`0+`) | Base |
| `#191` | **Sunkern** | 2 | Grass | `180` | Common | Common (`0+`) | Base |
| `#192` | **Sunflora** | 2 | Grass | `425` | Uncommon | Common (`0+`) | `240` |
| `#193` | **Yanma** | 2 | Bug / Flying | `390` | Common | Common (`0+`) | Base |
| `#194` | **Wooper** | 2 | Water / Ground | `210` | Common | Common (`0+`) | Base |
| `#195` | **Quagsire** | 2 | Water / Ground | `430` | Uncommon | Common (`0+`) | `300` |
| `#196` | **Espeon** | 2 | Psychic | `525` | Rare | Common (`0+`) | `180` |
| `#197` | **Umbreon** | 2 | Dark | `525` | Rare | Common (`0+`) | `180` |
| `#198` | **Murkrow** | 2 | Dark / Flying | `405` | Common | Common (`0+`) | Base |
| `#199` | **Slowking** | 2 | Water / Psychic | `490` | Rare | Common (`0+`) | `560` |
| `#200` | **Misdreavus** | 2 | Ghost | `435` | Uncommon | Uncommon (`250+`) | Base |
| `#201` | **Unown** | 2 | Psychic | `336` | Common | Common (`0+`) | Base |
| `#202` | **Wobbuffet** | 2 | Psychic | `405` | Uncommon | Uncommon (`250+`) | Base |
| `#203` | **Girafarig** | 2 | Normal / Psychic | `455` | Uncommon | Uncommon (`250+`) | Base |
| `#204` | **Pineco** | 2 | Bug | `290` | Common | Common (`0+`) | Base |
| `#205` | **Forretress** | 2 | Bug / Steel | `465` | Uncommon | Common (`0+`) | `360` |
| `#206` | **Dunsparce** | 2 | Normal | `415` | Common | Common (`0+`) | Base |
| `#207` | **Gligar** | 2 | Ground / Flying | `430` | Uncommon | Uncommon (`250+`) | Base |
| `#208` | **Steelix** | 2 | Steel / Ground | `510` | Rare | Uncommon (`250+`) | `820` |
| `#209` | **Snubbull** | 2 | Normal | `300` | Common | Common (`0+`) | Base |
| `#210` | **Granbull** | 2 | Normal | `450` | Uncommon | Common (`0+`) | `320` |
| `#211` | **Qwilfish** | 2 | Water / Poison | `440` | Uncommon | Uncommon (`250+`) | Base |
| `#212` | **Scizor** | 2 | Bug / Steel | `500` | Rare | Uncommon (`250+`) | `900` |
| `#213` | **Shuckle** | 2 | Bug / Rock | `505` | Uncommon | Uncommon (`250+`) | Base |
| `#214` | **Heracross** | 2 | Bug / Fighting | `500` | Rare | Uncommon (`250+`) | Base |
| `#215` | **Sneasel** | 2 | Dark / Ice | `430` | Uncommon | Uncommon (`250+`) | Base |
| `#216` | **Teddiursa** | 2 | Normal | `330` | Common | Common (`0+`) | Base |
| `#217` | **Ursaring** | 2 | Normal | `500` | Rare | Common (`0+`) | `520` |
| `#218` | **Slugma** | 2 | Fire | `250` | Common | Common (`0+`) | Base |
| `#219` | **Magcargo** | 2 | Fire / Rock | `430` | Uncommon | Common (`0+`) | `340` |
| `#220` | **Swinub** | 2 | Ice / Ground | `250` | Common | Common (`0+`) | Base |
| `#221` | **Piloswine** | 2 | Ice / Ground | `450` | Uncommon | Common (`0+`) | `360` |
| `#222` | **Corsola** | 2 | Water / Rock | `410` | Common | Common (`0+`) | Base |
| `#223` | **Remoraid** | 2 | Water | `300` | Common | Common (`0+`) | Base |
| `#224` | **Octillery** | 2 | Water | `480` | Uncommon | Common (`0+`) | `360` |
| `#225` | **Delibird** | 2 | Ice / Flying | `330` | Common | Common (`0+`) | Base |
| `#226` | **Mantine** | 2 | Water / Flying | `485` | Uncommon | Uncommon (`250+`) | Base |
| `#227` | **Skarmory** | 2 | Steel / Flying | `465` | Uncommon | Uncommon (`250+`) | Base |
| `#228` | **Houndour** | 2 | Dark / Fire | `330` | Common | Common (`0+`) | Base |
| `#229` | **Houndoom** | 2 | Dark / Fire | `500` | Rare | Common (`0+`) | `560` |
| `#230` | **Kingdra** | 2 | Water / Dragon | `540` | Rare | Common (`0+`) | `820` |
| `#231` | **Phanpy** | 2 | Ground | `330` | Common | Common (`0+`) | Base |
| `#232` | **Donphan** | 2 | Ground | `500` | Rare | Common (`0+`) | `520` |
| `#233` | **Porygon2** | 2 | Normal | `515` | Rare | Uncommon (`250+`) | `850` |
| `#234` | **Stantler** | 2 | Normal | `465` | Uncommon | Uncommon (`250+`) | Base |
| `#235` | **Smeargle** | 2 | Normal | `250` | Uncommon | Uncommon (`250+`) | Base |
| `#236` | **Tyrogue** | 2 | Fighting | `210` | Uncommon | Uncommon (`250+`) | Base |
| `#237` | **Hitmontop** | 2 | Fighting | `455` | Rare | Uncommon (`250+`) | `480` |
| `#238` | **Smoochum** | 2 | Ice / Psychic | `305` | Uncommon | Uncommon (`250+`) | Base |
| `#239` | **Elekid** | 2 | Electric | `360` | Uncommon | Uncommon (`250+`) | Base |
| `#240` | **Magby** | 2 | Fire | `365` | Uncommon | Uncommon (`250+`) | Base |
| `#241` | **Miltank** | 2 | Normal | `490` | Rare | Uncommon (`250+`) | Base |
| `#242` | **Blissey** | 2 | Normal | `540` | Rare | Uncommon (`250+`) | `820` |
| `#243` | **Raikou** | 2 | Electric | `580` | Legendary | Legendary (`1,600+`) | Base |
| `#244` | **Entei** | 2 | Fire | `580` | Legendary | Legendary (`1,600+`) | Base |
| `#245` | **Suicune** | 2 | Water | `580` | Legendary | Legendary (`1,600+`) | Base |
| `#246` | **Larvitar** | 2 | Rock / Ground | `300` | Uncommon | Pseudo-Legendary (`600+`) | Base |
| `#247` | **Pupitar** | 2 | Rock / Ground | `410` | Rare | Pseudo-Legendary (`600+`) | `950` |
| `#248` | **Tyranitar** | 2 | Rock / Dark | `600` | Pseudo-Legendary | Pseudo-Legendary (`600+`) | `1,450` |
| `#249` | **Lugia** | 2 | Psychic / Flying | `680` | Mythic | Mythic (`2,500+`) | Base |
| `#250` | **Ho-Oh** | 2 | Fire / Flying | `680` | Mythic | Mythic (`2,500+`) | Base |
| `#251` | **Celebi** | 2 | Psychic / Grass | `600` | Mythic | Mythic (`2,500+`) | Base |

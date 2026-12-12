from BaseClasses import Item, ItemClassification

ITEM_CODE_BASE = 0xBA5000  # "BAS" in hex, cute

# ── Weapons ──────────────────────────────────────────────────────────────────
# Organized by category and tier for logical progression
WEAPONS = {
    # Axes
    "Lumber Axe": {"tier": 0, "cat": "Axes", "game_id": "AxeLongOldLumber"},
    "Cleaver": {"tier": 0, "cat": "Axes", "game_id": "AxeShortCleaver"},
    "Hatchet": {"tier": 1, "cat": "Axes", "game_id": "AxeShortHatchet"},
    "Battle Axe": {"tier": 2, "cat": "Axes", "game_id": "AxeLongBattle"},
    "War Axe": {"tier": 2, "cat": "Axes", "game_id": "AxeLongWar"},
    "Dane Axe": {"tier": 3, "cat": "Axes", "game_id": "AxeLongDane"},
    "Double Axe": {"tier": 3, "cat": "Axes", "game_id": "AxeLongDouble"},
    "Executioner Axe": {"tier": 3, "cat": "Axes", "game_id": "AxeLongExecution"},
    # Swords
    "Seax": {"tier": 0, "cat": "Swords", "game_id": "SwordShortSeax"},
    "Warbrand": {"tier": 0, "cat": "Swords", "game_id": "SwordLongWarbrand"},
    "Short Sword": {"tier": 1, "cat": "Swords", "game_id": "SwordShortAntique"},
    "Long Sword": {"tier": 1, "cat": "Swords", "game_id": "SwordLongAntique"},
    "Broad Sword": {"tier": 2, "cat": "Swords", "game_id": "SwordLongBroad"},
    "Falchion": {"tier": 2, "cat": "Swords", "game_id": "SwordShortFalchion"},
    "Rapier": {"tier": 3, "cat": "Swords", "game_id": "SwordShortRapier"},
    "Claymore": {"tier": 3, "cat": "Swords", "game_id": "SwordLongClaymore"},
    # Greatswords
    "Execution Greatsword": {"tier": 0, "cat": "Greatswords", "game_id": "SwordGreatExecution"},
    "Antique Greatsword": {"tier": 1, "cat": "Greatswords", "game_id": "SwordGreatAntique"},
    "Common Greatsword": {"tier": 2, "cat": "Greatswords", "game_id": "SwordGreatCommon"},
    "Flamberge": {"tier": 3, "cat": "Greatswords", "game_id": "SwordGreatFlamberge"},
    "Zweihander": {"tier": 4, "cat": "Greatswords", "game_id": "SwordGreatZweihander"},
    # Daggers
    "Skinning Knife": {"tier": 0, "cat": "Daggers", "game_id": "DaggerSkinning"},
    "Antique Dagger": {"tier": 1, "cat": "Daggers", "game_id": "DaggerAntique"},
    "Common Dagger": {"tier": 2, "cat": "Daggers", "game_id": "DaggerCommon"},
    "Stiletto": {"tier": 3, "cat": "Daggers", "game_id": "DaggerStiletto"},
    # Maces / Blunt
    "Mallet": {"tier": 0, "cat": "Blunt", "game_id": "MaceLongMallet"},
    "Blacksmith Hammer": {"tier": 0, "cat": "Blunt", "game_id": "MaceShortBlacksmith"},
    "Morning Star": {"tier": 2, "cat": "Blunt", "game_id": "MaceShortMorningstar"},
    "War Hammer": {"tier": 3, "cat": "Blunt", "game_id": "MaceLongWarhammer"},
    "Flanged Mace": {"tier": 3, "cat": "Blunt", "game_id": "MaceLongFlanged"},
    # Spears
    "Hayfork": {"tier": 0, "cat": "Spears", "game_id": "SpearHayfork"},
    "Javelin": {"tier": 1, "cat": "Spears", "game_id": "SpearJavelin"},
    "Spear": {"tier": 2, "cat": "Spears", "game_id": "SpearCommon"},
    "Halberd": {"tier": 3, "cat": "Spears", "game_id": "SpearHalberd"},
    # Staves
    "Shaman Staff": {"tier": 0, "cat": "Staves", "game_id": "StaffShaman"},
    "Druid Staff": {"tier": 1, "cat": "Staves", "game_id": "StaffDruid"},
    "Scholar Staff": {"tier": 2, "cat": "Staves", "game_id": "StaffScholar"},
    # Shields
    "Wooden Buckler": {"tier": 1, "cat": "Shields", "game_id": "BucklerWooden"},
    "Metal Buckler": {"tier": 2, "cat": "Shields", "game_id": "BucklerMetal"},
    "Duelist Buckler": {"tier": 3, "cat": "Shields", "game_id": "BucklerDuelist"},
    "Tribal Shield": {"tier": 2, "cat": "Shields", "game_id": "ShieldTribal"},
    "Tower Shield": {"tier": 3, "cat": "Shields", "game_id": "ShieldTower"},
    # Bows
    "Old Bow": {"tier": 1, "cat": "Bows", "game_id": "BowOld"},
    "Common Bow": {"tier": 2, "cat": "Bows", "game_id": "BowCommon"},
    # Faction Weapons — Khar-Tib
    "Khar-Tib Double Axe": {"tier": 2, "cat": "Khar-Tib", "game_id": "AxeKharTibDouble"},
    "Khar-Tib Warpick": {"tier": 2, "cat": "Khar-Tib", "game_id": "AxeLongKharTibWarpick"},
    "Khar-Tib Haladie": {"tier": 2, "cat": "Khar-Tib", "game_id": "DaggerKharTibHaladie"},
    "Khar-Tib Khopesh": {"tier": 3, "cat": "Khar-Tib", "game_id": "SwordKharTibKhopesh"},
    "Khar-Tib Shield": {"tier": 3, "cat": "Khar-Tib", "game_id": "ShieldKharTib"},
    # Faction Weapons — Sentara
    "Sentara Harpoon": {"tier": 1, "cat": "Sentara", "game_id": "SpearSentaraHarpoon"},
    "Sentara Boarding Axe": {"tier": 2, "cat": "Sentara", "game_id": "AxeSentaraBoardingAxe"},
    "Sentara Cutlass": {"tier": 2, "cat": "Sentara", "game_id": "SwordSentaraCutlass"},
    # Faction Weapons — Rakta
    "Rakta Kama": {"tier": 0, "cat": "Rakta", "game_id": "AxeShortRaktaKama"},
    "Rakta Kanabo": {"tier": 1, "cat": "Rakta", "game_id": "MaceLongRaktaKanabo"},
    "Rakta Sai": {"tier": 2, "cat": "Rakta", "game_id": "DaggerRaktaSai"},
    "Rakta Katana": {"tier": 3, "cat": "Rakta", "game_id": "SwordRaktaKatana"},
    "Rakta Naginata": {"tier": 3, "cat": "Rakta", "game_id": "SpearRaktaNaginata"},
    # Faction Weapons — Madene
    "Madene Short Axe": {"tier": 4, "cat": "Madene", "game_id": "AxeShortMadlu"},
    "Madene Boomerang": {"tier": 4, "cat": "Madene", "game_id": "MadluBoomerang"},
    "Madene Flail": {"tier": 4, "cat": "Madene", "game_id": "MadluFlail"},
    "Madene Icicle Sword": {"tier": 4, "cat": "Madene", "game_id": "MadluSwordIcicle"},
}

# ── Spells ───────────────────────────────────────────────────────────────────
SPELLS = {
    "Fire Spell": {"game_id": "SpellFire"},
    "Fire Merge Spell": {"game_id": "SpellFireMerge"},
    "Gravity Spell": {"game_id": "SpellGravity"},
    "Gravity Merge Spell": {"game_id": "SpellGravityMerge"},
    "Lightning Spell": {"game_id": "SpellLightning"},
    "Lightning Merge Spell": {"game_id": "SpellLightningMerge"},
}

PROGRESSIVE_SPELLS = {
    "Progressive Fire": {},
    "Progressive Gravity": {},
    "Progressive Lightning": {},
}

# ── Skills (selected interesting ones as items) ─────────────────────────────
SKILL_ITEMS = {
    "Skill: Chain Lightning": {"game_id": "ChainLightning"},
    "Skill: Fire Breath": {"game_id": "FireBreath"},
    "Skill: Force Choke": {"game_id": "ForceChoke"},
    "Skill: Force Punch": {"game_id": "ForcePunch"},
    "Skill: Gravity Hammer": {"game_id": "GravityHammer"},
    "Skill: Lightning Strike": {"game_id": "LightningStrike"},
    "Skill: Boomerang": {"game_id": "Boomerang"},
    "Skill: Dive Strike": {"game_id": "DiveStrike"},
    "Skill: Fly Kick": {"game_id": "Flykick"},
    "Skill: Feather Fall": {"game_id": "FeatherFall"},
    "Skill: Combat Focus": {"game_id": "CombatFocus"},
    "Skill: Emergency Exit": {"game_id": "EmergencyExit"},
    "Skill: Dilation Bubble": {"game_id": "DilationBubble"},
    "Skill: Conflagration": {"game_id": "Conflagration"},
    "Skill: Electromagnetism": {"game_id": "Electromagnetism"},
    "Skill: Airstrike": {"game_id": "Airstrike"},
    "Skill: Arcwire": {"game_id": "Arcwire"},
    "Skill: Brute Force": {"game_id": "BruteForce"},
    "Skill: Discombobulate": {"game_id": "Discombobulate"},
    "Skill: Focused Reflexes": {"game_id": "FocusedReflexes"},
    "Skill: Burning Grasp": {"game_id": "BurningGrasp"},
    "Skill: Floating Grasp": {"game_id": "FloatingGrasp"},
    "Skill: Boost Jump": {"game_id": "BoostJump"},
    "Skill: Charge Speed Boost": {"game_id": "ChargeSpeedBoost"},
}

# ── Levels ───────────────────────────────────────────────────────────────────
LEVEL_UNLOCKS = {
    "Level: Arena": {"game_id": "Arena"},
    "Level: Canyon": {"game_id": "Canyon"},
    "Level: Citadel": {"game_id": "Citadel"},
    "Level: Kharese Fortress": {"game_id": "KharTibDesert"},
    "Level: Madene Neutralizer": {"game_id": "MadluMountains"},
    "Level: Town Square": {"game_id": "Market"},
    "Level: Raike Temple": {"game_id": "RaktaDojo"},
    "Level: Sanctuary": {"game_id": "Sanctuary"},
    "Level: Sentari Shipwreck": {"game_id": "SentaraShip"},
    "Level: Outpost": {"game_id": "DungeonOutpost"},
    "Level: Dalgarian Ruin": {"game_id": "DungeonDalgarian"},
    "Level: Dalgarian Forge": {"game_id": "DungeonForge"},
    "Level: Dalgarian Senate": {"game_id": "DungeonSenate"},
    "Level: Dalgarian Temple": {"game_id": "DungeonTemple"},
    "Level: Dalgarian Townsquare": {"game_id": "DungeonTownsquare"},
    "Level: Dalgarian Museum": {"game_id": "DungeonMuseum"},
    "Level: Dalgarian Lake": {"game_id": "DungeonUndergroundLake"},
    "Level: Dalgarian Waterfall": {"game_id": "DungeonMonumentalWaterfall"},
    "Level: Dalgarian Refinery": {"game_id": "DungeonRefinary"},
    "Level: Outpost Chapel": {"game_id": "DungeonChapel"},
    "Level: Outpost Library": {"game_id": "DungeonLibrary"},
    "Level: Outpost Watermill": {"game_id": "DungeonWatermill"},
    "Level: Outpost Viaduct": {"game_id": "DungeonViaductZipline"},
    "Level: Outpost Terrace": {"game_id": "DungeonCliffTerrace"},
    "Level: Outpost Coastal Fort": {"game_id": "DungeonCoastalFort"},
    "Level: Outpost Underpass": {"game_id": "DungeonBelowTheBridge"},
    "Level: Outpost Fallen Corridor": {"game_id": "DungeonFallenCorridor"},
}

# ── Crystals ─────────────────────────────────────────────────────────────────
CRYSTAL_ITEMS = {
    "Fire Crystal T1": {"game_id": "CrystalFireT1", "tier": 1},
    "Fire Crystal T2": {"game_id": "CrystalFireT2", "tier": 2},
    "Fire Crystal T3": {"game_id": "CrystalFireT3", "tier": 3},
    "Gravity Crystal T1": {"game_id": "CrystalGravityT1", "tier": 1},
    "Gravity Crystal T2": {"game_id": "CrystalGravityT2", "tier": 2},
    "Gravity Crystal T3": {"game_id": "CrystalGravityT3", "tier": 3},
    "Lightning Crystal T1": {"game_id": "CrystalLightningT1", "tier": 1},
    "Lightning Crystal T2": {"game_id": "CrystalLightningT2", "tier": 2},
    "Lightning Crystal T3": {"game_id": "CrystalLightningT3", "tier": 3},
    "Body Crystal T1": {"game_id": "CrystalBodyT1", "tier": 1},
    "Body Crystal T2": {"game_id": "CrystalBodyT2", "tier": 2},
    "Body Crystal T3": {"game_id": "CrystalBodyT3", "tier": 3},
    "Mind Crystal T1": {"game_id": "CrystalMindT1", "tier": 1},
    "Mind Crystal T2": {"game_id": "CrystalMindT2", "tier": 2},
    "Mind Crystal T3": {"game_id": "CrystalMindT3", "tier": 3},
}

# ── Potions ──────────────────────────────────────────────────────────────────
POTION_ITEMS = {
    "Health Potion": {"game_id": "PotionHealth"},
    "Fire Rum": {"game_id": "PotionRumFire"},
    "Gravity Rum": {"game_id": "PotionRumGravity"},
    "Lightning Rum": {"game_id": "PotionRumLightning"},
}

# ── Traps ────────────────────────────────────────────────────────────────────
TRAP_ITEMS = {
    "Enemy Ambush Trap": {},
    "Weapon Break Trap": {},
    "Gravity Reversal Trap": {},
    "Disarm Trap": {},
    "Slow Motion Trap": {},
}

# ── Filler / Useful ─────────────────────────────────────────────────────────
FILLER_ITEMS = {
    "Combat XP Boost": {"count": 20},
    "Gold Coins": {"count": 15},
    "Arrow Bundle": {"count": 10},
    "Bomb Quiver - Fire": {"count": 3, "game_id": "BombQuiverFire"},
    "Bomb Quiver - Gravity": {"count": 3, "game_id": "BombQuiverGravity"},
    "Bomb Quiver - Lightning": {"count": 3, "game_id": "BombQuiverLightning"},
}

# ── Victory ──────────────────────────────────────────────────────────────────
VICTORY_ITEMS = {
    "Crystal Convergence": {},
    "Kill Count Trophy": {},
    "Dungeon Master Medal": {},
    "Spell Mastery Seal": {},
    "Wave Warrior Badge": {},
}

# ── Build the unified item_table ─────────────────────────────────────────────
item_table = {}

for name, data in WEAPONS.items():
    item_table[name] = {
        "classification": ItemClassification.useful if data["tier"] <= 1
        else ItemClassification.progression if data["tier"] >= 3
        else ItemClassification.useful,
        **data,
    }

for name, data in SPELLS.items():
    item_table[name] = {"classification": ItemClassification.progression, **data}

for name, data in PROGRESSIVE_SPELLS.items():
    item_table[name] = {"classification": ItemClassification.progression, "count": 2, **data}

for name, data in SKILL_ITEMS.items():
    item_table[name] = {"classification": ItemClassification.progression, **data}

for name, data in LEVEL_UNLOCKS.items():
    item_table[name] = {"classification": ItemClassification.progression, **data}

for name, data in CRYSTAL_ITEMS.items():
    cls = ItemClassification.progression if data["tier"] >= 2 else ItemClassification.useful
    item_table[name] = {"classification": cls, **data}

for name, data in POTION_ITEMS.items():
    item_table[name] = {"classification": ItemClassification.useful, **data}

for name, data in TRAP_ITEMS.items():
    item_table[name] = {"classification": ItemClassification.trap, **data}

for name, data in FILLER_ITEMS.items():
    item_table[name] = {"classification": ItemClassification.filler, **data}

for name, data in VICTORY_ITEMS.items():
    item_table[name] = {"classification": ItemClassification.progression, **data}

# ── Item name groups ─────────────────────────────────────────────────────────
item_name_groups = {
    "Weapons": set(WEAPONS.keys()),
    "Spells": set(SPELLS.keys()),
    "Progressive Spells": set(PROGRESSIVE_SPELLS.keys()),
    "Skills": set(SKILL_ITEMS.keys()),
    "Levels": set(LEVEL_UNLOCKS.keys()),
    "Crystals": set(CRYSTAL_ITEMS.keys()),
    "Potions": set(POTION_ITEMS.keys()),
    "Traps": set(TRAP_ITEMS.keys()),
}


class BASItem(Item):
    game = "Blade and Sorcery"

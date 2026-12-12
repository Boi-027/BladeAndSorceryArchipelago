from BaseClasses import Location

LOCATION_CODE_BASE = 0xBA5000

# ── Level Clear locations ────────────────────────────────────────────────────
# Completing a level in sandbox/survival mode
LEVEL_CLEAR_LOCATIONS = {
    # Arena levels — sandbox clear
    "Arena - Sandbox Clear": {"region": "Arena Levels"},
    "Canyon - Sandbox Clear": {"region": "Arena Levels"},
    "Citadel - Sandbox Clear": {"region": "Arena Levels"},
    "Town Square - Sandbox Clear": {"region": "Arena Levels"},
    "Sanctuary - Sandbox Clear": {"region": "Arena Levels"},
    "Kharese Fortress - Sandbox Clear": {"region": "Faction Levels"},
    "Madene Neutralizer - Sandbox Clear": {"region": "Faction Levels"},
    "Raike Temple - Sandbox Clear": {"region": "Faction Levels"},
    "Sentari Shipwreck - Sandbox Clear": {"region": "Faction Levels"},
}

# ── Survival Wave locations ──────────────────────────────────────────────────
# Every N waves survived counts as a check
SURVIVAL_LOCATIONS = {}
_arena_maps = [
    ("Arena", "Arena Levels"),
    ("Canyon", "Arena Levels"),
    ("Citadel", "Arena Levels"),
    ("Town Square", "Arena Levels"),
    ("Sanctuary", "Arena Levels"),
    ("Kharese Fortress", "Faction Levels"),
    ("Madene Neutralizer", "Faction Levels"),
    ("Raike Temple", "Faction Levels"),
    ("Sentari Shipwreck", "Faction Levels"),
]
for map_name, region in _arena_maps:
    for wave_milestone in [5, 10, 15, 20]:
        name = f"{map_name} - Survive Wave {wave_milestone}"
        SURVIVAL_LOCATIONS[name] = {"region": region}

# ── Dungeon locations ────────────────────────────────────────────────────────
DUNGEON_LOCATIONS = {
    # Outpost chain
    "Outpost - Complete": {"region": "Outpost Dungeons"},
    "Outpost Chapel - Complete": {"region": "Outpost Dungeons"},
    "Outpost Library - Complete": {"region": "Outpost Dungeons"},
    "Outpost Watermill - Complete": {"region": "Outpost Dungeons"},
    "Outpost Viaduct - Complete": {"region": "Outpost Dungeons"},
    "Outpost Terrace - Complete": {"region": "Outpost Dungeons"},
    "Outpost Coastal Fort - Complete": {"region": "Outpost Dungeons"},
    "Outpost Underpass - Complete": {"region": "Outpost Dungeons"},
    "Outpost Fallen Corridor - Complete": {"region": "Outpost Dungeons"},
    # Dalgarian chain
    "Dalgarian Ruin - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Forge - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Senate - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Temple - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Townsquare - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Museum - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Lake - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Waterfall - Complete": {"region": "Dalgarian Dungeons"},
    "Dalgarian Refinery - Complete": {"region": "Dalgarian Dungeons"},
}

# ── Crystal Hunt locations ───────────────────────────────────────────────────
CRYSTAL_HUNT_LOCATIONS = {
    "Crystal Hunt - Outpost Clear": {"region": "Crystal Hunts"},
    "Crystal Hunt - Dalgarian Ruin Clear": {"region": "Crystal Hunts"},
    "Crystal Hunt - Home Clear": {"region": "Crystal Hunts"},
    "Crystal Hunt 1 Complete": {"region": "Crystal Hunts"},
    "Crystal Hunt 2 Complete": {"region": "Crystal Hunts"},
    "Crystal Hunt 3 Complete": {"region": "Crystal Hunts"},
    "Crystal Hunt 4 Complete": {"region": "Crystal Hunts"},
    "Crystal Hunt 5 Complete": {"region": "Crystal Hunts"},
}

# ── Kill milestones ──────────────────────────────────────────────────────────
KILL_MILESTONES = {
    "Defeat 10 Enemies": {"region": "Menu"},
    "Defeat 25 Enemies": {"region": "Menu"},
    "Defeat 50 Enemies": {"region": "Menu"},
    "Defeat 100 Enemies": {"region": "Menu"},
    "Defeat 200 Enemies": {"region": "Menu"},
    "Defeat 500 Enemies": {"region": "Menu"},
    "Defeat 750 Enemies": {"region": "Menu"},
    "Defeat 1000 Enemies": {"region": "Menu"},
    "Defeat 1500 Enemies": {"region": "Menu"},
    "Defeat 2000 Enemies": {"region": "Menu"},
    "Defeat 2500 Enemies": {"region": "Menu"},
    "Defeat 3000 Enemies": {"region": "Menu"},
    "Defeat 5000 Enemies": {"region": "Menu"},
    "Defeat 7500 Enemies": {"region": "Menu"},
    "Defeat 10000 Enemies": {"region": "Menu"},
}

# ── Skill Tree locations (unlocking a skill is a check) ─────────────────────
SKILL_LOCATIONS = {
    "Learn: Chain Lightning": {"region": "Lightning Skills"},
    "Learn: Lightning Strike": {"region": "Lightning Skills"},
    "Learn: Electromagnetism": {"region": "Lightning Skills"},
    "Learn: Arcwire": {"region": "Lightning Skills"},
    "Learn: Fire Breath": {"region": "Fire Skills"},
    "Learn: Conflagration": {"region": "Fire Skills"},
    "Learn: Burning Grasp": {"region": "Fire Skills"},
    "Learn: Fan The Flames": {"region": "Fire Skills"},
    "Learn: Force Choke": {"region": "Gravity Skills"},
    "Learn: Force Punch": {"region": "Gravity Skills"},
    "Learn: Gravity Hammer": {"region": "Gravity Skills"},
    "Learn: Floating Grasp": {"region": "Gravity Skills"},
    "Learn: Dive Strike": {"region": "Body Skills"},
    "Learn: Fly Kick": {"region": "Body Skills"},
    "Learn: Brute Force": {"region": "Body Skills"},
    "Learn: Boost Jump": {"region": "Body Skills"},
    "Learn: Combat Focus": {"region": "Mind Skills"},
    "Learn: Dilation Bubble": {"region": "Mind Skills"},
    "Learn: Focused Reflexes": {"region": "Mind Skills"},
    "Learn: Discombobulate": {"region": "Mind Skills"},
    "Learn: Emergency Exit": {"region": "Mind Skills"},
}

# ── Victory ──────────────────────────────────────────────────────────────────
VICTORY_LOCATIONS = {
    "Crystal Convergence Complete": {"region": "Endgame"},
    "Kill Count Goal Reached": {"region": "Menu"},
    "All Dungeons Cleared": {"region": "Endgame"},
    "All Spells Mastered": {"region": "Endgame"},
    "All Waves Conquered": {"region": "Endgame"},
}

# ── Build unified table ─────────────────────────────────────────────────────
location_table = {}
location_table.update(LEVEL_CLEAR_LOCATIONS)
location_table.update(SURVIVAL_LOCATIONS)
location_table.update(DUNGEON_LOCATIONS)
location_table.update(CRYSTAL_HUNT_LOCATIONS)
location_table.update(KILL_MILESTONES)
location_table.update(SKILL_LOCATIONS)
location_table.update(VICTORY_LOCATIONS)

location_name_groups = {
    "Level Clears": set(LEVEL_CLEAR_LOCATIONS.keys()),
    "Survival Waves": set(SURVIVAL_LOCATIONS.keys()),
    "Dungeons": set(DUNGEON_LOCATIONS.keys()),
    "Crystal Hunts": set(CRYSTAL_HUNT_LOCATIONS.keys()),
    "Kill Milestones": set(KILL_MILESTONES.keys()),
    "Skill Unlocks": set(SKILL_LOCATIONS.keys()),
}


class BASLocation(Location):
    game = "Blade and Sorcery"

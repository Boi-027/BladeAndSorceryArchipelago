# Blade and Sorcery Archipelago

![status: early alpha](https://img.shields.io/badge/status-early%20alpha-orange)

A multiworld randomizer for **Blade and Sorcery**, the VR physics-driven combat sandbox. Weapons, spells, skills, levels, and crystals are shuffled across the multiworld — slash your way through arenas, dungeons, and survival waves to send checks to yourself and other players.

## Features

- **62 weapons** randomized across the multiworld, tiered T0–T4 by power — locked weapons are hidden from the spawner and blocked from shops until received
- **6 spells** (Fire, Gravity, Lightning + their merge forms) as individual or **progressive** items
- **24 skills** from the skill tree shuffled into the pool (Chain Lightning, Force Choke, Dive Strike, etc.)
- **27 level unlocks** — arena maps and dungeon levels are gated until you receive them
- **15 crystals** (T1–T3 across 5 elements) needed for endgame goals
- **In-game item delivery** — received items unlock instantly with on-screen messages
- **5 trap types**: Enemy Ambush, Weapon Break, Gravity Reversal, Disarm, Slow Motion
- **Death Link** support — die together with your multiworld friends
- **6 goal options**: Crystal Convergence, Kill Count, Dungeon Master, All Spells, Wave Warrior, or All Goals
- **Harmony patches** for spell gating, shop filtering, container loot replacement, and skill tree integration
- **State persistence** — progress saves to JSON so you can quit and resume

## Requirements

- **Blade and Sorcery** (PC/VR, Steam)
- **Archipelago** 0.6.0 or later
- **.NET Framework 4.7.2** (included with the game)

## Install

### Archipelago World (Server)

Copy `blade_and_sorcery.apworld` into your Archipelago `custom_worlds` folder:

```
<Archipelago Install>/custom_worlds/blade_and_sorcery.apworld
```

Or copy the `worlds/blade_and_sorcery/` folder directly into `<Archipelago>/worlds/`.

### Game Mod (Client)

1. Build the `BASArchipelago` project:
   ```
   cd BASArchipelago
   dotnet build -c Release
   ```
2. Create a mod folder in your B&S mods directory:
   ```
   %USERPROFILE%\Documents\My Games\BladeAndSorcery\Mods\Archipelago\
   ```
3. Copy these files from `bin/Release/net472/` into that folder:
   - `BASArchipelago.dll`
   - `Archipelago.MultiClient.Net.dll`
   - `0Harmony.dll`
   - All `MonoMod.*.dll` and `Mono.Cecil*.dll` files
4. Also copy from the project root:
   - `manifest.json`
   - `archipelago_config.json`
5. Edit `archipelago_config.json` with your server address, port, and slot name.
6. Launch Blade and Sorcery — the mod connects automatically on load.

## Play

1. Generate a multiworld seed with "Blade and Sorcery" as one of the games
2. Start the Archipelago server
3. Launch Blade and Sorcery with the mod installed
4. The mod auto-connects using `archipelago_config.json` — received items appear as on-screen messages and unlock immediately

## Checks

| Category | Checks | Description |
|----------|--------|-------------|
| **Level Clears** | 9 | Complete a sandbox session on each arena map |
| **Survival Waves** | 36 | Survive wave 5/10/15/20 on each of 9 maps |
| **Dungeon Clears** | 18 | Complete each Outpost and Dalgarian dungeon |
| **Crystal Hunts** | 8 | Complete crystal hunt objectives |
| **Kill Milestones** | 15 | Defeat 10 / 25 / 50 / 100 / 200 / 500 / 750 / 1K / 1.5K / 2K / 2.5K / 3K / 5K / 7.5K / 10K enemies |
| **Skill Unlocks** | 21 | Learn each skill in the skill tree |
| **Victory** | 5 | One per goal type |
| | **~112** | **Total checks** |

## Goals

| Goal | How to Win |
|------|-----------|
| **Crystal Convergence** (default) | Collect enough crystals and complete crystal hunts to reach Endgame |
| **Kill Count** | Reach a configurable kill target (default 1,000) |
| **Dungeon Master** | Clear all 18 dungeons |
| **All Spells** | Collect every spell |
| **Wave Warrior** | Survive wave 20 on every arena map |
| **All Goals** | Complete all of the above |

## Options

| Option | Default | Range | Description |
|--------|---------|-------|-------------|
| `goal` | `crystal_convergence` | 6 choices | Win condition — see Goals table above |
| `death_link` | Off | On/Off | Die together with other DeathLink players |
| `starting_weapons` | 2 | 0–5 | Random weapons you begin with |
| `progressive_spells` | On | On/Off | Spells unlock as Progressive Fire/Gravity/Lightning (base then merge) |
| `survival_waves_per_check` | 5 | 1–10 | Waves survived per check on each map |
| `crystal_hunt_required` | 3 | 1–10 | Crystal hunts needed to access Endgame |
| `trap_percentage` | 15 | 0–100 | Percentage of filler items replaced with traps |
| `kill_count_goal` | 1000 | 100–10000 | Kill target for Kill Count / All Goals |

### YAML Example

```yaml
Blade and Sorcery:
  goal: crystal_convergence
  death_link: false
  starting_weapons: 2
  progressive_spells: true
  survival_waves_per_check: 5
  crystal_hunt_required: 3
  trap_percentage: 15
  kill_count_goal: 1000
```

## Logic

The world has 12 regions connected by access rules:

- **Menu** → Arena Levels (need any weapon), Outpost Dungeons (need weapon + Outpost unlock), Skill regions (need corresponding spell), Crystal Hunts (need spell + weapon)
- **Arena Levels** → Faction Levels (need a faction level unlock)
- **Outpost Dungeons** → Dalgarian Dungeons (need a spell + Dalgarian Ruin unlock)
- **Crystal Hunts** → Endgame (need N crystal hunt completions)

## Project Structure

```
├── worlds/blade_and_sorcery/     # Archipelago world (Python)
│   ├── __init__.py               # BASWorld class
│   ├── items.py                  # Weapons, spells, skills, crystals, traps, filler
│   ├── locations.py              # All check definitions
│   ├── regions.py                # Region graph (12 regions)
│   ├── options.py                # Player-facing options
│   └── rules.py                  # Access rules and victory conditions
├── BASArchipelago/               # ThunderRoad client mod (C#)
│   ├── ArchipelagoMod.cs         # Main mod — connection, item receipt, traps
│   ├── WaveEventHandler.cs       # Survival wave + dungeon tracking
│   ├── ItemGateHandler.cs        # Weapon name ↔ game ID mapping
│   ├── Patches/
│   │   ├── SpellPatches.cs       # Block unowned spells via Harmony
│   │   ├── ItemSpawnerPatches.cs # Filter locked weapons from spawner/shop
│   │   ├── ContainerPatches.cs   # Replace locked loot + gate skills
│   │   └── WaveSpawnerPatches.cs # Hook wave completion events
│   ├── manifest.json             # B&S mod manifest
│   ├── archipelago_config.json   # Default connection config
│   └── BASArchipelago.csproj     # .NET 4.7.2 project
├── .gitignore
├── LICENSE
└── README.md
```

## Status

Early alpha. The world generates and the mod compiles, but it has not been tested in-game yet. Known gaps:

- No in-game connection UI (config file only)
- Victory items for Kill Count, Dungeon Master, All Spells, and Wave Warrior goals are not yet granted by the client mod
- Harmony patch targets (method names) have not been verified against the live game
- Wave milestone thresholds are hardcoded to 5/10/15/20 regardless of the `survival_waves_per_check` option

from dataclasses import dataclass
from Options import (
    Toggle, DefaultOnToggle, Range, Choice, PerGameCommonOptions,
)


class DeathLink(Toggle):
    """When you die in Blade and Sorcery, other DeathLink players die too."""
    display_name = "Death Link"


class StartingWeapons(Range):
    """How many random weapons you start with (before finding any checks)."""
    display_name = "Starting Weapons"
    range_start = 0
    range_end = 5
    default = 2


class ProgressiveSpells(DefaultOnToggle):
    """Spells unlock as Progressive Fire / Progressive Gravity / Progressive Lightning
    (base → merge) instead of being individual items."""
    display_name = "Progressive Spells"


class SurvivalWavesPerCheck(Range):
    """Every N survival waves cleared on a map counts as a location check."""
    display_name = "Survival Waves per Check"
    range_start = 1
    range_end = 10
    default = 5


class CrystalHuntRequired(Range):
    """How many crystal hunt completions are needed to access the final region."""
    display_name = "Crystal Hunts Required for Goal"
    range_start = 1
    range_end = 10
    default = 3


class TrapPercentage(Range):
    """Percentage of filler items replaced with traps."""
    display_name = "Trap Percentage"
    range_start = 0
    range_end = 100
    default = 15


class Goal(Choice):
    """What you need to do to win.
    Crystal Convergence: Collect enough crystals and complete the Crystal Convergence.
    Kill Count: Reach a target number of total kills.
    Dungeon Master: Clear all 18 dungeons (Outpost + Dalgarian).
    All Spells: Collect every spell (or progressive spell).
    Wave Warrior: Survive wave 20 on every arena map.
    All Goals: Complete every goal above."""
    display_name = "Goal"
    option_crystal_convergence = 0
    option_kill_count = 1
    option_dungeon_master = 2
    option_all_spells = 3
    option_wave_warrior = 4
    option_all_goals = 5
    default = 0


class KillCountGoal(Range):
    """Total kills needed to win when Goal is set to Kill Count or All Goals."""
    display_name = "Kill Count Goal"
    range_start = 100
    range_end = 10000
    default = 1000


@dataclass
class BASOptions(PerGameCommonOptions):
    death_link: DeathLink
    starting_weapons: StartingWeapons
    progressive_spells: ProgressiveSpells
    survival_waves_per_check: SurvivalWavesPerCheck
    crystal_hunt_required: CrystalHuntRequired
    trap_percentage: TrapPercentage
    goal: Goal
    kill_count_goal: KillCountGoal

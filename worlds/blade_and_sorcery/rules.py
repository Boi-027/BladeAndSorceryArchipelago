from worlds.generic.Rules import set_rule


def _has_any_weapon(state, player) -> bool:
    """Player has at least one weapon of any kind."""
    from .items import WEAPONS
    return any(state.has(name, player) for name in WEAPONS)


def _has_spell(state, player, element: str) -> bool:
    return (state.has(f"{element} Spell", player) or
            state.has(f"Progressive {element}", player))


def _has_any_spell(state, player) -> bool:
    return (_has_spell(state, player, "Fire") or
            _has_spell(state, player, "Gravity") or
            _has_spell(state, player, "Lightning"))


def _has_level(state, player, level_name: str) -> bool:
    return state.has(f"Level: {level_name}", player)


def _crystal_hunt_count(state, player) -> int:
    count = 0
    from .items import CRYSTAL_ITEMS
    for name in CRYSTAL_ITEMS:
        if state.has(name, player):
            count += 1
    return count


def set_rules(world) -> None:
    player = world.player
    multiworld = world.multiworld

    # Arena Levels: need at least one weapon
    set_rule(
        multiworld.get_entrance("Menu -> Arena Levels", player),
        lambda state: _has_any_weapon(state, player),
    )

    # Faction Levels: need faction-specific level unlocks
    set_rule(
        multiworld.get_entrance("Arena Levels -> Faction Levels", player),
        lambda state: (
            _has_level(state, player, "Kharese Fortress") or
            _has_level(state, player, "Raike Temple") or
            _has_level(state, player, "Sentari Shipwreck") or
            _has_level(state, player, "Madene Neutralizer")
        ),
    )

    # Outpost Dungeons: need a weapon and a level unlock
    set_rule(
        multiworld.get_entrance("Menu -> Outpost Dungeons", player),
        lambda state: (
            _has_any_weapon(state, player) and
            _has_level(state, player, "Outpost")
        ),
    )

    # Dalgarian Dungeons: need spells + deeper level unlock
    set_rule(
        multiworld.get_entrance("Outpost Dungeons -> Dalgarian Dungeons", player),
        lambda state: (
            _has_any_spell(state, player) and
            _has_level(state, player, "Dalgarian Ruin")
        ),
    )

    # Skill regions need their corresponding spell
    set_rule(
        multiworld.get_entrance("Menu -> Lightning Skills", player),
        lambda state: _has_spell(state, player, "Lightning"),
    )
    set_rule(
        multiworld.get_entrance("Menu -> Fire Skills", player),
        lambda state: _has_spell(state, player, "Fire"),
    )
    set_rule(
        multiworld.get_entrance("Menu -> Gravity Skills", player),
        lambda state: _has_spell(state, player, "Gravity"),
    )
    set_rule(
        multiworld.get_entrance("Menu -> Body Skills", player),
        lambda state: _has_any_weapon(state, player),
    )
    set_rule(
        multiworld.get_entrance("Menu -> Mind Skills", player),
        lambda state: _has_any_spell(state, player),
    )

    # Crystal Hunts: need at least one spell and dungeon access
    set_rule(
        multiworld.get_entrance("Menu -> Crystal Hunts", player),
        lambda state: (
            _has_any_spell(state, player) and
            _has_any_weapon(state, player)
        ),
    )

    # Endgame: need enough crystal hunts done
    required = world.options.crystal_hunt_required.value
    set_rule(
        multiworld.get_entrance("Crystal Hunts -> Endgame", player),
        lambda state: _crystal_hunt_count(state, player) >= required,
    )

    # Victory condition based on goal option
    goal = world.options.goal.value
    if goal == 0:  # crystal_convergence
        multiworld.completion_condition[player] = (
            lambda state: state.has("Crystal Convergence", player)
        )
    elif goal == 1:  # kill_count
        multiworld.completion_condition[player] = (
            lambda state: state.has("Kill Count Trophy", player)
        )
    elif goal == 2:  # dungeon_master
        multiworld.completion_condition[player] = (
            lambda state: state.has("Dungeon Master Medal", player)
        )
    elif goal == 3:  # all_spells
        multiworld.completion_condition[player] = (
            lambda state: state.has("Spell Mastery Seal", player)
        )
    elif goal == 4:  # wave_warrior
        multiworld.completion_condition[player] = (
            lambda state: state.has("Wave Warrior Badge", player)
        )
    elif goal == 5:  # all_goals
        multiworld.completion_condition[player] = (
            lambda state: (
                state.has("Crystal Convergence", player) and
                state.has("Kill Count Trophy", player) and
                state.has("Dungeon Master Medal", player) and
                state.has("Spell Mastery Seal", player) and
                state.has("Wave Warrior Badge", player)
            )
        )

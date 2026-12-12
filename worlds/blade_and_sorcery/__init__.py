"""
Blade and Sorcery Archipelago World
"""

from typing import List, Dict, Any
from BaseClasses import ItemClassification, Region, Location, Item, Tutorial
from worlds.AutoWorld import World, WebWorld
from .items import BASItem, item_table, item_name_groups, ITEM_CODE_BASE
from .locations import BASLocation, location_table, location_name_groups, LOCATION_CODE_BASE
from .options import BASOptions
from .regions import create_regions
from .rules import set_rules


class BASWebWorld(WebWorld):
    theme = "dirt"
    tutorials = [
        Tutorial(
            "Setup Guide",
            "A guide to setting up the Blade and Sorcery Archipelago mod.",
            "English",
            "setup_en.md",
            "setup/en",
            ["Archipelago"],
        )
    ]


class BASWorld(World):
    """
    Blade and Sorcery is a VR combat sandbox where you fight enemies with
    physics-driven melee, magic, and archery. In Archipelago mode, weapons,
    spells, skills, levels, and crystals are randomized across the multiworld.
    Complete dungeon clears, survival waves, and crystal hunts to find checks
    for yourself and other players.
    """

    game = "Blade and Sorcery"
    web = BASWebWorld()
    options_dataclass = BASOptions
    options: BASOptions

    item_name_to_id = {name: ITEM_CODE_BASE + i for i, name in enumerate(item_table)}
    location_name_to_id = {name: LOCATION_CODE_BASE + i for i, name in enumerate(location_table)}
    item_name_groups = item_name_groups
    location_name_groups = location_name_groups

    def create_regions(self) -> None:
        create_regions(self)

    def create_items(self) -> None:
        item_pool: List[Item] = []
        items_created = set()

        # Create all items from item_table
        for name, data in item_table.items():
            classification = data["classification"]
            count = data.get("count", 1)
            for _ in range(count):
                item_pool.append(self.create_item(name))
            items_created.add(name)

        # Pad with filler if needed
        location_count = len(self.multiworld.get_unfilled_locations(self.player))
        while len(item_pool) < location_count:
            item_pool.append(self.create_item("Combat XP Boost"))

        # Trim if too many
        while len(item_pool) > location_count:
            # Remove a filler item
            for i in range(len(item_pool) - 1, -1, -1):
                if item_pool[i].classification == ItemClassification.filler:
                    item_pool.pop(i)
                    break
            else:
                item_pool.pop()

        self.multiworld.itempool += item_pool

    def create_item(self, name: str) -> Item:
        data = item_table.get(name, {"classification": ItemClassification.filler})
        return BASItem(name, data["classification"], self.item_name_to_id.get(name), self.player)

    def set_rules(self) -> None:
        set_rules(self)

    def fill_slot_data(self) -> Dict[str, Any]:
        return {
            "death_link": self.options.death_link.value,
            "starting_weapons": self.options.starting_weapons.value,
            "progressive_spells": self.options.progressive_spells.value,
            "survival_waves_per_check": self.options.survival_waves_per_check.value,
            "crystal_hunt_required": self.options.crystal_hunt_required.value,
            "trap_percentage": self.options.trap_percentage.value,
            "goal": self.options.goal.value,
            "kill_count_goal": self.options.kill_count_goal.value,
        }

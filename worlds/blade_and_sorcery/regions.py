from BaseClasses import Region
from .locations import BASLocation, location_table, LOCATION_CODE_BASE


def create_regions(world) -> None:
    player = world.player
    multiworld = world.multiworld

    # Define all regions
    region_names = [
        "Menu",
        "Arena Levels",
        "Faction Levels",
        "Outpost Dungeons",
        "Dalgarian Dungeons",
        "Crystal Hunts",
        "Lightning Skills",
        "Fire Skills",
        "Gravity Skills",
        "Body Skills",
        "Mind Skills",
        "Endgame",
    ]

    regions = {"Menu": Region("Menu", player, multiworld)}
    for name in region_names:
        if name != "Menu":
            regions[name] = Region(name, player, multiworld)

    # Add locations to their regions
    for loc_name, loc_data in location_table.items():
        region_name = loc_data["region"]
        region = regions[region_name]
        loc_id = LOCATION_CODE_BASE + list(location_table.keys()).index(loc_name)
        location = BASLocation(player, loc_name, loc_id, region)
        region.locations.append(location)

    # Connect regions: Menu is the hub
    regions["Menu"].connect(regions["Arena Levels"])
    regions["Menu"].connect(regions["Outpost Dungeons"])
    regions["Menu"].connect(regions["Crystal Hunts"])

    # Skill regions branch from Menu (need spells to access)
    regions["Menu"].connect(regions["Lightning Skills"])
    regions["Menu"].connect(regions["Fire Skills"])
    regions["Menu"].connect(regions["Gravity Skills"])
    regions["Menu"].connect(regions["Body Skills"])
    regions["Menu"].connect(regions["Mind Skills"])

    # Faction levels need specific level unlocks
    regions["Arena Levels"].connect(regions["Faction Levels"])

    # Dalgarian dungeons are deeper, accessed from Outpost
    regions["Outpost Dungeons"].connect(regions["Dalgarian Dungeons"])

    # Endgame accessed from Crystal Hunts
    regions["Crystal Hunts"].connect(regions["Endgame"])

    for region in regions.values():
        multiworld.regions.append(region)

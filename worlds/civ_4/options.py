from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle


class Techsanity(DefaultOnToggle):
    """
    Shuffles technologies into the multiworld.
    You need the real techs to research the locations corresponding to the technologies that require them.
    """

    display_name = "Techsanity"

class TechsanityEraGates(Range):
    """
    Requires you to have a certain percentage of technologies in a given era before the next era's locations are in logic.
    Prevents you from needing to research extremely expensive technologies early, before you have the infrastructure.
    Currently requires all previous eras to reach the threshold.
    """

    display_name = "Gate Technology Locations by Era"

    range_start = 0
    range_end = 80
    default = 50

class GPsanity(Range):
    """
    Turns great person bulbs into locations in the multiworld.
    This also includes Great Generals and Great Spies.
    Change to 0 to fully disable GPsanity.
    Warning: Currently not biased towards lower numbers, so be careful with high numbers.
    """

    display_name = "GPsanity"

    range_start = 0
    range_end = 10
    default = 3

class WorldWondersanity(DefaultOnToggle):
    """
    Turns completed World Wonders into locations in the multiworld.
    Warning: As wonders are still limited to one in the world, you may need to start a new game to realistically build them.
    """

    display_name = "World Wonders"

class NationalWondersanity(DefaultOnToggle):
    """
    Turns completed National Wonders into locations in the multiworld.
    """

    display_name = "National Wonders"

class Resourcesanity(DefaultOnToggle):
    """
    Turns connected resources into locations in the multiworld.
    Only counts resources connected to the capital.
    """

    display_name = "Resources"

class UniqueUnitItems(DefaultOnToggle):
    """
    Adds the ability to build unique units to the item pool.
    May not add every item if there aren't enough locations to fill.
    """

    display_name = "Unique Units"

class UniqueBuildingItems(Toggle):
    """
    Adds the ability to build unique buildings to the item pool.
    May not add every item if there aren't enough locations to fill.
    Warning: Can cause in-game lag on entering city screens and breaks with non-AP World Civilizations.
    """

    display_name = "Unique Buildings"

class PeekableLocations(Choice):
    """
    Lets you see what items are on various locations.
    Great People lets you see what's on a GP "bulb" like you would a technology.
    All also adds peeks to wonders and techs.
    """
    display_name = "Peekable Locations"
    option_none = 0
    option_great_people = 1
    option_all = 2
    default = 2

class ConquestVictoryOptions(Choice):
    """
    Enables the Conquest Victory as an option to complete the seed.
    Easier options logically require better military units to be completable.
    """
    display_name = "Conquest Victory"
    option_easy = 3
    option_medium = 2
    option_hard = 1
    option_none = 0
    default = 3

class DominationVictoryOptions(Choice):
    """
    Enables the Domination Victory as an option to complete the seed.
    Easier options logically require better military units to be completable.
    """
    display_name = "Domination Victory"
    option_easy = 3
    option_medium = 2
    option_hard = 1
    option_none = 0
    default = 3

class CulturalVictoryOptions(Choice):
    """
    Enables the Cultural Victory as an option to complete the seed.
    Easier options logically require better cultural technologies to be completable.
    """
    display_name = "Cultural Victory"
    option_easy = 3
    option_medium = 2
    option_hard = 1
    option_none = 0
    default = 3

class DiplomaticVictoryOptions(Choice):
    """
    Enables the Diplomatic Victory as an option to complete the seed.
    Easy only logically requires using The United Nations and food improving technologies,
    while Hard may require using the Apostolic Palace and Organized Religion for missionaries
    """
    display_name = "Diplomatic Victory"
    option_easy = 1
    option_hard = 2
    option_none = 0
    default = 1

class SpaceshipVictoryOptions(Choice):
    """
    Enables the Spaceship Victory as an option to complete the seed.
    Hard only logically requires the spaceship technologies to be completable,
    while Easy also requires various ways to improve production.
    """
    display_name = "Spaceship Victory"
    option_easy = 2
    option_hard = 1
    option_none = 0
    default = 2

@dataclass
class Civ4Options(PerGameCommonOptions):
    techsanity: Techsanity
    techsanity_era_gates: TechsanityEraGates
    gpsanity: GPsanity
    world_wondersanity: WorldWondersanity
    national_wondersanity: NationalWondersanity
    resourcesanity: Resourcesanity
    unique_units: UniqueUnitItems
    unique_buildings: UniqueBuildingItems
    peekable_locations: PeekableLocations
    conquest_victory: ConquestVictoryOptions
    domination_victory: DominationVictoryOptions
    cultural_victory: CulturalVictoryOptions
    diplomatic_victory: DiplomaticVictoryOptions
    spaceship_victory: SpaceshipVictoryOptions

option_groups = [
    OptionGroup(
        "Techsanity Options",
        [Techsanity, TechsanityEraGates]
    ),
    OptionGroup(
        "Wondersanity Options",
        [WorldWondersanity, NationalWondersanity],
    ),
    OptionGroup(
        "Victory Options",
        [ConquestVictoryOptions, DominationVictoryOptions, CulturalVictoryOptions, DiplomaticVictoryOptions, SpaceshipVictoryOptions],
    )
]


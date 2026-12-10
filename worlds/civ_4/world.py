from collections.abc import Mapping
from typing import Any, ClassVar

from Options import OptionError
from worlds.AutoWorld import World

from . import items, locations, regions, rules, constants
#from . import web_world
from . import options as civ4_options  # rename due to a name conflict with World.options

class Civ4World(World):
    game = "Civilization IV"

    # This is how we associate the options defined in our options.py with our world.
    # (Note: options.py has been imported as "civ4_options" at the top of this file to avoid a name conflict)
    options_dataclass = civ4_options.Civ4Options
    options: civ4_options.Civ4Options  # Common mistake: This has to be a colon (:), not an equals sign (=).

    # Our world class must have a static location_name_to_id and item_name_to_id defined.
    # We define these in regions.py and items.py respectively, so we just set them here.
    location_name_to_id = constants.LOCATION_NAME_TO_ID
    item_name_to_id = constants.ITEM_NAME_TO_ID

    item_name_groups: ClassVar[dict[str, set[str]]] = constants.ITEM_NAME_GROUPS

    # There is always one region that the generator starts from & assumes you can always go back to.
    origin_region_name = "Initial"

    # Our world class must have certain functions ("steps") that get called during generation.
    # The main ones are: create_regions, set_rules, create_items.
    def generate_early(self):
        if (self.options.conquest_victory == 0 and self.options.domination_victory == 0 and self.options.cultural_victory == 0 and
                self.options.diplomatic_victory == 0 and self.options.spaceship_victory == 0):
            raise OptionError("Must include at least one valid victory condition.")

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    # Our world class must also have a create_item function that can create any one of our items by name at any time.
    # We also put this in a different file, the same one that create_items is in.
    def create_item(self, name: str) -> items.Civ4Item:
        return items.create_item_with_correct_classification(self, name)

    # For features such as item links and panic-method start inventory, AP may ask your world to create extra filler.
    # The way it does this is by calling get_filler_item_name.
    # For this purpose, your world *must* have at least one infinitely repeatable item (usually filler).
    # You must override this function and return this infinitely repeatable item's name.
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    # There may be data that the game client will need to modify the behavior of the game.
    # This is what slot_data exists for. Upon every client connection, the slot's slot_data is sent to the client.
    # slot_data is just a dictionary using basic types, that will be converted to json when sent to the client.
    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        return self.options.as_dict(
            "techsanity",
            "techsanity_era_gates",
            "gpsanity",
            "world_wondersanity",
            "national_wondersanity",
            "resourcesanity",
            "unique_units",
            "unique_buildings",
            "peekable_locations",
            "conquest_victory",
            "domination_victory",
            "cultural_victory",
            "diplomatic_victory",
            "spaceship_victory",
        )

from GameInformation import *
from toolbox import ToolDict

"""
This file contains the classes for simple bots that play Monopoly under simple heuristics.

For example an "aggresive" bot might buy or bid highly on every property while
a "passive" bot may only be interested in buying or bidding on uncontested color sets.
"""


# Bot Requirements

# Can make choices about the following
#       Whether to buy a property or put it up for auction.
#       Whether to build a house or leave it blank
#           Build down to a threshold?
#       Whether or not to trade
#           What trades to accept vs decline
#           Counter-offers??
#       Whether to pay bail / use a get out of jail free or take a chance on the dice
#       Whether to sell houses or mortgage properties when they have fees due but not enough funds to directly pay


# Bot Information
#
# LIMITATIONS
#
# They only try to build houses on one color set at a time
#
# BEHAVIORS
#
# When required to raise funds to pay a debt they do so in the following order
#       1 - Mortgage properties that are not monopolized
#       2 - Mortgage properties that are monopolized
#       3 - Sell houses
#
# They calculate the value of a property as the expected rent times a desirability factor plus the amount they can get back my mortgaging the property.
# The desirability factor is calculated using the product of the following
#       1 - An availability factor raised to a power equal to the number of properties in the set that are unowned
#       2 - A deterrent factor raised to a power equal to the number of properties in the set owned by other players
#       3 - A chast factor raised to a power equal to the number of properties in the set owned by the player


"""
availability factor  --  For each unowned property in the set, increase the perceived value of a property by this factor
chase factor         --  For each property in the set, if the player owns it multiply the perceived value by this factor
deterrent factor     --  For each property in the set, if another player owns it multiply the perceived value by this amount
house weights        --  Weights representing how much each rent value (from baseline to hotel) contributes to the final rent expectation
minimum reserve      --  The amount of money the bot will stay above when purchasing houses
"""
PERSONALITY_DATA_MAP = {
    "aggressive": {  # TODO Rename to greedy?
        "availability factor": 1.5,
        "chase factor": 3,
        "deterrent factor": 1,
        "house weights": [0, 0.1, 0.1, 0.2, 0.3, 0.3],
        "minimum reserve": 0
    },

    "passive": {
        "availability factor": 2,
        "chase factor": 2,
        "deterrent factor": 0,
        "house weights": [0.5, 0.3, 0.1, 0.1, 0, 0],
        "minimum reserve": 500
    },

    "balanced": {
        "availability factor": 1,
        "chase factor": 2,
        "deterrent factor": 0.5,
        "house weights": [0.05, 0.1, 0.15, 0.2, 0.2, 0.15, 0.1],
        "minimum reserve": 250
    }
}

class SimpleBot:
    def __init__(self, game_controller, player, personality: str):
        self.controller = game_controller
        self.player = player

        self.personality = personality
        personality_data = PERSONALITY_DATA_MAP[personality]

        self.availability_factor = personality_data["availability factor"]
        self.chase_factor = personality_data["chase factor"]
        self.deterrent_factor = personality_data["deterrent factor"]

        self.house_weights = personality_data["house weights"]

        self.minimum_reserve = personality_data["minimum reserve"]

    def calculate_perceived_value(self, property, record_value: bool=True) -> float | int:
        """
        This function calculates a value used to determine whether a player will buy a property.
        """
        property_name = property.name
        property_type = property.type

        property_information = DEED_INFORMATION[property_type][property_name]

        mortgage_value = property.mortgage_value

        property_set_names = property.set_names


        if property_type == "property":
            rent_values = [property_information["rent"][num_houses] for num_houses in (0, 1, 2, 3, 4, 5)]

            rent_expectations = [rent_values[i] * self.house_weights[i] for i in (0, 1, 2, 3, 4, 5)]

            expected_rent = sum(rent_expectations)


        elif property_type == "utility":
            expected_rent = 28  # 7 times 4 (expected dice roll times baseline dice multiplier)
        elif property_type == "railroad":
            expected_rent = 25


        all_players = self.controller.players.values()
        opponent_properties = []

        for player in all_players:
            if player == self.player:
                continue

            if player.owned_properties == []:
                continue

            opponent_properties.extend(player.owned_properties)


        owned_by_self, owned_by_others, set_total = 0, 0, len(property_set_names)
        for property_name in property_set_names:
            if property_name in self.player.owned_properties:
                owned_by_self += 1
            elif property_name in opponent_properties:
                owned_by_others += 1

        owned_by_none = set_total - owned_by_self - owned_by_others


        desirability_factor =   (self.availability_factor ** owned_by_none) * \
                                (self.deterrent_factor ** owned_by_others) * \
                                (self.chase_factor ** owned_by_self)


        perceived_value = int(expected_rent * desirability_factor + mortgage_value)

        if record_value is True:
            self.controller.record_event(self.player, f"Values {property.name} at ${perceived_value} ({int(expected_rent)} * {desirability_factor} + {mortgage_value})")

        return perceived_value

    def prompt_purchase(self, property) -> bool:
        """
        This function prompts the player to see if they would like to purchase the passed property.
        """
        perceived_property_value = self.calculate_perceived_value(property)

        if property.price < perceived_property_value:
            self.controller.record_event(self.player, f"${perceived_property_value} > ${property.price} -> will purchase.")
            return True

        self.controller.record_event(self.player, f"${perceived_property_value} < ${property.price} -> will not purchase.")
        return False

    def prompt_trade(self):
        pass

    def prompt_bail(self) -> bool:
        """
        This function prompts the player to see if they would like to attempt to leave jail.
        """
        # TODO Build in the choice to specifically choose between paying and saving the get out of jail card?

        def wants_to_leave() -> bool:
            pass  # TODO determine if the player is in a game state where they would prefer to stay in jail 
                  # e.g. all properties purchased

        if wants_to_leave() is False:
            return False
        
        return True

    def prompt_bid(self, property, current_bid: int) -> tuple:
        """
        This function prompts the bot to bid on a property.
        The returned tuple is of the shape (x, y) where x is a boolean representing if it will bid,
        and y is an integer representing how much they will bid (or None if it will not bid).
        """
        perceived_value = self.calculate_perceived_value(property, record_value=False)

        if perceived_value >= current_bid + 10:
            return True, current_bid + 10

        return False, None

    def get_monopolized_sets(self) -> list:
        checked_colors = []
        set_statuses = {color: None for color in DEED_NAMES["property"]}

        player_properties = self.player.get_properties()

        # Determining which colors are monopolized
        for property in player_properties:
            property_color = property.set_color

            if property_color in ("white", "black"):
                continue

            if property_color in checked_colors:
                continue

            set_statuses[property_color] = property.monopolized
            checked_colors.append(property_color)
        
        monopolized_sets = [color for color in set_statuses if set_statuses[color] == True]

        return monopolized_sets

    def categorize_properties(self, properties) -> tuple:
        improved_properties = {}  # Mopolized sets with houses on at least one property
        monopolized_properties = {}  # Monopolized sets without houses
        non_monopolized_properties = {}  # Sets that are not monopolized

        # Categorizing each property
        for property_name in self.player.owned_properties:
            property = properties[property_name]

            if property.mortgaged is True:
                continue

            if property.monopolized is False or property.type in ("utility", "railroad"):
                non_monopolized_properties[property_name] = property.mortgage_value
            else:
                set_family = property.get_set_family()

                set_improved = False                
                for property in set_family:
                    if property.num_houses > 0:
                        set_improved = True
                        break

                if set_improved is True:
                    for property in set_family:
                        if property.num_houses == 0:
                            continue

                        improved_properties[property.name] = property.house_price

                else:
                    for property in set_family:
                        monopolized_properties[property.name] = property.mortgage_value

        mortgage_values = ToolDict(non_monopolized_properties)
        monopolized_mortgage_values = ToolDict(monopolized_properties)
        house_values = ToolDict(improved_properties)

        return mortgage_values, monopolized_mortgage_values, house_values

    def get_upgradable_sets(self, properties, monopolized_sets: list) -> ToolDict:
        set_options = ToolDict()

        for monopolized_color in monopolized_sets:
            set_names = DEED_NAMES["property"][monopolized_color]
            property_checking = set_names[0]

            if properties[property_checking].num_houses == 0:
                house_price = DEED_INFORMATION["property"][property_checking]["house price"]

                set_options.add(monopolized_color, house_price)
            elif properties[property_checking].num_houses == 5:
                print("HAS HOTEL!")

        return set_options

    def upgrade_set(self, names_upgrading: list, set_upgrading: str, properties):

        house_price = DEED_INFORMATION["property"][names_upgrading[0]]["house price"]

        # Once a set has been selected, iteratively building houses while there is enough money to do so.
        while self.player.money - house_price > self.minimum_reserve:
            house_counts = self.controller.board.get_house_counts(set_upgrading).values()
            unique_house_counts = list(set(house_counts))

            if len(unique_house_counts) == 1 and unique_house_counts[0] == 5:
                self.controller.record_event(self.player, "All properties in set have a hotel")
                break

            for property_name in names_upgrading:
                build_successful = properties[property_name].try_build_house()

                if build_successful is False:
                    print("Build unsuccessful, breaking")
                    break

    def __repr__(self):
        return f"{self.personality} bot"

class AggressiveBot(SimpleBot):
    def __init__(self, game_controller, player, personality: str):
        super().__init__(game_controller, player, personality)

    def get_preferred_set(self, properties, monopolized_sets: list) -> tuple:
        set_found = False

        # Checking if there is already a set partially upgraded
        # TODO If there is more than 1 set partially upgraded, which set to continue upgrading
        # TODO If there are two sets partially upgraded, have the bot sell houses on one to upgrade the other
        for monopolized_color in monopolized_sets:
            set_names = DEED_NAMES["property"][monopolized_color]

            for name in set_names:
                if properties[name].num_houses in (1, 2, 3, 4):
                    set_upgrading = monopolized_color
                    names_upgrading = DEED_NAMES["property"][set_upgrading]
                    
                    set_found = True
            
            if set_found:
                break

        return set_found, names_upgrading

    def prompt_develop(self):
        """
        Prompts a player to see if they would like to build and houses, and goes through the process if they .
        """
        
        properties = self.controller.get_properties()
        monopolized_sets = self.get_monopolized_sets()

        if len(monopolized_sets) == 0:  # The player has no sets to develop
            return

        if len(monopolized_sets) == 1:  # The player has monopolized exactly 1 set
            set_upgrading = monopolized_sets[0]
            names_upgrading = DEED_NAMES["property"][set_upgrading]

        elif len(monopolized_sets) > 1:  # The player has monopolized more than 1 set
            set_found, names_upgrading = self.get_preferred_set()

            # Deciding which set to upgrade if there are multiple options
            if set_found is False:

                set_options = self.get_upgradable_sets()

                most_expensive_color = set_options.get_max_value_key()

                set_upgrading = most_expensive_color

            self.controller.record_event(self.player, f"Chose {set_upgrading} out of {monopolized_sets}")
    
            names_upgrading = DEED_NAMES["property"][set_upgrading]

            self.upgrade_set(names_upgrading, set_upgrading, properties)

    def prompt_undevelop(self, money_due: int):
        """
        Prompts a user to sell houses and/or mortgage properties to fund an outstanding debt.
        """
        properties = self.controller.get_properties()

        mortgage_values, monopolized_mortgage_values, house_values = self.categorize_properties()

        # Iteratively selling properties
        while self.player.money < money_due:
            if mortgage_values.is_empty() is False:                 # Priority 1 - Mortgage unmonopolized properties
                set_modifying = mortgage_values
            elif monopolized_mortgage_values.is_empty() is False:   # Priority 2 - Mortgage monopolized properties
                set_modifying = monopolized_mortgage_values
            elif house_values.is_empty() is False:                  # Priority 3 - Sell houses
                set_modifying = house_values

            property_modifying = set_modifying.get_min_value_key()

            property = properties[property_modifying]

            if set_modifying == mortgage_values or set_modifying == monopolized_mortgage_values:
                property.try_mortgage()
                set_modifying.remove(property.name)

            elif set_modifying == house_values:

                property.try_sell_house()
                house_values.remove(property.name)

                set_family = property.get_set_family()
                new_house_counts = [prop.num_houses for prop in set_family]

                # If none of the properties have houses, add them all to the appropriate set and go to the next iteration. 
                if new_house_counts == [0] * len(set_family):
                    for property in set_family:
                        monopolized_mortgage_values.add(property.name, property.mortgage_value)
                    continue

                max_house_count = max(new_house_counts)
                can_sell_again = [property for property in set_family if property.num_houses == max_house_count and property not in house_values]

                # Find the properties that can be sold and add them to the dictionary again (collisions are fine)
                for property in can_sell_again:
                    house_values.add(property.name, property.house_price)

    def prompt_unmortgage(self):
        """
        This function prompts a player to see if they would like to unmortgage any properties.
        """
        player_properties = self.player.get_properties()
        mortgage_statuses = [property.mortgaged for property in player_properties]

        if True not in mortgage_statuses:
            return

        priority1_properties = ToolDict()  # The properties that would be monopolized if not mortgaged
        priority2_properties = ToolDict()  # The other properties

        # This loop sorts the player's properties into the relevant dictionaries
        checked_colors = []
        for property in player_properties:
            property_color = property.set_color

            if property_color in checked_colors:
                continue

            set_family = property.get_set_family()
            set_owners = [family_property.owner for family_property in set_family]
            
            if property_color in ("black", "white"):
                relevant_dict = priority2_properties
            elif len(set(set_owners)) == 1:  # If the player owns all of the properties in the set
                relevant_dict = priority1_properties
            else:
                relevant_dict = priority2_properties

            for family_property in set_family:

                if family_property.owner != self.player:
                    continue

                if family_property.mortgaged is False:
                    continue

                relevant_dict.add(family_property, family_property.unmortgage_cost)

            checked_colors.append(property_color)

        # If there is nothing to unmortgage
        if priority1_properties.is_empty() is True and priority2_properties.is_empty() is True:
            return

        # If there is a color set that is monopolized, but (at least partly) mortgaged
        elif priority1_properties.is_empty() is False:

            if self.personality in ("aggressive", "balanced"):
                most_expensive_property = priority1_properties.get_max_value_key()
                set_family = most_expensive_property.get_set_family()
            elif self.personality in ("passive"):
                cheapest_property = priority1_properties.get_min_value_key()
                set_family = cheapest_property.get_set_family()

            prop_owners = [str(prop.owner) for prop in set_family]
            self.controller.record_event("All", str(prop_owners))
            self.controller.record_event(self.player, f"Can complete the {property.set_color}s", )

            for property in set_family:
                
                if property.mortgaged is False:
                    continue

                if self.player.money - property.unmortgage_cost > self.minimum_reserve:
                    
                    mortage_statuses = [property.mortgaged for property in set_family]
                    self.controller.record_event("All", str(mortage_statuses), special_case=True)

                    priority1_properties.remove(property)

                    property.try_unmortgage()
                else:
                    self.controller.record_event(self.player, f"Too poor to unmortgage {property}")

        else:
            if self.personality in ("aggressive", "balanced"):
                property_func = priority2_properties.get_max_value_key
            elif self.personality in ("passive"):
                property_func = priority2_properties.get_min_value_key

            while self.player.money - property_func().unmortgage_cost > self.minimum_reserve:
                property_unmortgaging = property_func()
                property_unmortgaging.try_unmortgage()

                priority2_properties.remove(property_unmortgaging)

                if priority2_properties.is_empty() is True:
                    break


#  elif self.personality == "passive":  # Builds the cheapest houses
#     cheapest_color = set_options.get_min_value_key()

#     set_upgrading = cheapest_color

# elif self.personality == "balanced":  # Builds houses to maximize rent once done
#     money_to_spend = self.player.money - self.minimum_reserve

#     max_rent = 0
#     best_color = None

#     for color in monopolized_sets:
#         set_names = DEED_NAMES["property"][color]
#         set_size = len(set_names)

#         house_price = DEED_INFORMATION["property"][set_names[0]]["house price"]

#         buyable_houses = money_to_spend // house_price // set_size
#         if buyable_houses > 5:
#             buyable_houses = 5

#         attainable_rent = DEED_INFORMATION["property"][set_names[0]]["rent"][buyable_houses]

#         if attainable_rent > max_rent:
#             max_rent = attainable_rent
#             best_color = color
    
#     set_upgrading = best_color


# if self.personality == "aggressive" or self.personality == "balanced":  # Sells cheaper properties first
#     property_modifying = set_modifying.get_min_value_key()
# elif self.personality == "passive":                                     # Sells expensive properties first
#     property_modifying = set_modifying.get_max_value_key()

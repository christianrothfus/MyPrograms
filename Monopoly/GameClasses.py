from GameInformation import DEED_INFORMATION, DEED_NAMES

"""
This file contains the classes that are used to represent game objects such as a property.
"""

class SpecialTile:
    def __init__(self, game_controller, type, name):
        self.controller = game_controller

        self.name=name
        self.type=type


class Go(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Go", name)


    def tile_entered(self, player):
        self.controller.passed_go(player)


class Chance(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Chance", name)

    def tile_entered(self, player):
        self.draw_chance_card(player)


    def draw_chance_card(self, player):
        self.controller.record_event(player, "Drew a chance card")

        chance_deck = self.controller.board.chance_deck

        card_drawn = chance_deck.pop()
        card_drawn.take_card_action(player)

        chance_deck.insert(0, card_drawn)


class CommunityChest(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Community Chest", name)
    

    def tile_entered(self, player):
        self.draw_community_chest_card(player)
    

    def draw_community_chest_card(self, player):
        self.controller.record_event(player, "Drew a community chest card")
        community_chest_deck = self.controller.board.chance_deck

        card_drawn = community_chest_deck.pop()
        card_drawn.take_card_action(player)

        community_chest_deck.insert(0, card_drawn)


class Tax(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Tax", name)

        TAX_MAPPING = {
            "Income Tax": 200,
            "Luxury Tax": 100
        }

        self.tax_charged = TAX_MAPPING[name]


    def tile_entered(self, player):
        self.controller.record_event(player, f"Landed on {self.name}")
        self.controller.charge_player_money(player, self.tax_charged)


class Jail(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Jail", name)

    def tile_entered(self, player):
        if player.jailed is False:
            self.controller.record_event(player, "Visiting jail")
        else:
            self.controller.record_event(player, "In jail")
        return


class ToJail(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Go to jail", name)
    
    
    def tile_entered(self, player):
        self.controller.jail_player(player)


class FreeParking(SpecialTile):
    def __init__(self, game_controller, name):
        super().__init__(game_controller, "Free Parking", name)
    

    def tile_entered(self, player):
        self.controller.record_event(player, "Landed on free parking")
        # TODO Add option to allow tax money to go to free parking collectible upon entry
        return


class Deed:
    def __init__(self, game_controller, card_name: str, card_type: str, rent_function):
        self.controller = game_controller

        self.name = card_name
        self.type = card_type

        self.purchased = False
        self.mortgaged = False

        self.owner = None
        self.monopolized = False

        self.price = DEED_INFORMATION[card_type][card_name]["price"]
        self.mortgage_value = self.price // 2
        self.unmortgage_cost = int(self.mortgage_value * 1.1)

        self.set_color = DEED_INFORMATION[card_type][card_name]["set color"]
        self.set_names = DEED_NAMES[card_type][self.set_color]

        self.get_rent = rent_function

    def tile_entered(self, player, dice_roll: int=0):

        def auction() -> tuple:
            pass  # TODO Functionality for auctions  # TODO add this to the GameController
            # return buyer, purchase_price

        def complete_purchase(buyer, purchase_price):
                     
            self.purchased = True
            self.owner = buyer

            self.controller.charge_player_money(player, purchase_price)
            self.owner.net_worth += self.mortgage_value
            self.owner.owned_properties.append(self.name)

            self.controller.record_event(self.owner, f"Purchased {self.name}")

            if self.is_monopolized() is True:
                set_family = self.get_set_family()
                for property in set_family:
                    property.monopolized = True

            if self.type == "railroad":
                self.owner.num_railroads_owned += 1
            elif self.type == "utility":
                self.owner.num_utilities_owned += 1            


        if self.purchased is True:

            if player != self.owner:
                self.charge_rent(player, dice_roll)
            else:
                self.controller.record_event(player, f"Visiting {self.name} as owner")

            return

        if player.money >= self.price:
            buying_property = player.prompt_purchase(self)
        else:
            self.controller.record_event(player, f"Too poor to purchase {self.name}")
            buying_property = False

        if not buying_property:
            # auction_winner, auction_price = auction()
            # complete_purchase(auction_winner, auction_price)
            return
        
        complete_purchase(player, self.price)


    def charge_rent(self, visitor, dice_roll: int):
        if self.type == "utility":
            rent_due = self.get_rent(dice_roll)
        else:
            rent_due = self.get_rent()

        self.controller.record_event(visitor, f"Owes {self.owner} ${rent_due} for {self.name}")

        rent_paid = self.controller.charge_player_money(visitor, rent_due, debtor=self.owner)
        
        if rent_paid is True:
            self.controller.award_player_money(self.owner, rent_due)


    def try_mortgage(self):

        if self.mortgaged is True:
            return

        if self.monopolized is True:
            if self.controller.valid_configuration(self.name, selling=True) is False:
                self.controller.record_event(self.owner, f"Cannot mortgage a property when siblings have a house")
                return

        self.controller.record_event(self.owner, f"Mortgaged {self.name} ({self.owner.money} -> {self.owner.money + self.mortgage_value})")

        self.controller.award_player_money(self.owner, self.mortgage_value)
        self.owner.net_worth -= self.mortgage_value

        self.mortgaged = True

        if self.monopolized is True:
            self.unmonopolize_set()


    def try_unmortgage(self):

        money_required = int(self.mortgage_value * 1.1)

        if self.owner.money <= money_required:
            return
        
        if self.mortgaged is False:
            raise Exception("Cannot unmortgage an unmortgaged property")

        self.controller.record_event(self.owner, f"Unmortgaged {self.name}")

        self.controller.charge_player_money(self.owner, money_required)
        self.owner.net_worth += self.mortgage_value

        self.mortgaged = False

        if self.is_monopolized() is True:
            self.monopolize_set()


    def is_monopolized(self) -> bool:
        """
        Returns a boolean representing if the property color is monopolized for the purpose of building houses.
        """
        if self.type == "utility" or self.type == "railroad":
            return False

        set_family = self.get_set_family()
        set_owners = [property.owner for property in set_family]
        mortgage_statuses = [property.mortgaged for property in set_family]


        if None in set_owners:  # If one or more properties are still unowned
            return False

        if len(set(set_owners)) > 1:  # If two or more people own a property in the color set
            return False
        
        if True in mortgage_statuses:  # If any of the properties are mortgaged
            return False
        

        self.controller.record_event(self.owner, f"Completed the {self.set_color} set!", special_case=True)
        return True


    def get_set_family(self) -> list:
        """
        Returns a list containing the Property classes of each property in the color set.
        """
        all_properties = self.controller.get_properties()
        set_family = [all_properties[property_name] for property_name in self.set_names]
        return set_family


    def exchange_ownership(self, new_owner) -> None:
        """
        Updates the 'owner' attribute to a new player and updates other attributes accordingly.\n
        Returns None.
        """
        self.owner.owned_properties.remove(self.name)
        new_owner.owned_properties.append(self.name)

        if self.mortgaged is False:
            self.owner.net_worth -= self.mortgage_value
            new_owner.net_worth += self.mortgage_value

        if self.type == "utility":
            self.owner.num_utilities_owned -= 1
            new_owner.num_utilities_owned += 1

        elif self.type == "railroad":
            self.owner.num_railroads_owned -= 1
            new_owner.num_railroads_owned += 1

        self.controller.record_event(self.owner, f"{self.name} -> {new_owner}")
        self.owner = new_owner


        if self.is_monopolized():
            self.monopolize_set()
        else:
            self.unmonopolize_set()


    def monopolize_set(self) -> None:
        """
        Updates the 'monopolized' attribute of each property in the set to True.\n
        Returns None.
        """
        set_family = self.get_set_family()

        for property in set_family:
            property.monopolized = True
    
    
    def unmonopolize_set(self) -> None:
        """
        Updates the 'monopolized' attribute of each property in the set to False.\n
        Returns None.
        """
        set_family = self.get_set_family()

        for property in set_family:
            property.monopolized = False

    def __repr__(self):
        return f"{self.name} ({self.set_color})"



class Property(Deed):
    def __init__(self, game_controller, card_name):
        super().__init__(game_controller, card_name, "property", self.get_rent)

        self.house_price = DEED_INFORMATION["property"][card_name]["house price"]
        self.num_houses = 0


    def get_rent(self):
        rent_charging = DEED_INFORMATION["property"][self.name]["rent"][self.num_houses]

        if self.num_houses == 0 and self.monopolized:
            rent_charging *= 2
        
        return rent_charging


    def try_build_house(self):
        if self.monopolized is False:
            return


        if self.num_houses == 4:
            if self.controller.hotels_remaining == 0:
                print("WARNING")
                self.record_event(self.owner, f"All hotels placed, no more to buy.", special_case=True)
                return  # TODO build bot handling for if it is trying to build hotels, but none are left

        elif self.num_houses < 4:
            if self.controller.houses_remaining == 0:
                print("WARNING")
                self.controller.record_event(self.owner, f"All houses placed, no more to buy.", special_case=True)
                return  # TODO Return False so that the bot can stop building


        if self.owner.money - self.house_price < self.owner.decision_maker.minimum_reserve:
            return

        if self.controller.valid_configuration(self.name, selling=False) is True:
            self.controller.record_event(self.owner, f"House built on {self.name} ({self.num_houses} -> {self.num_houses + 1})")

            self.controller.charge_player_money(self.owner, self.house_price)
            self.owner.net_worth += self.house_price // 2

            if self.num_houses == 4:
                self.controller.houses_remaining += 4
                self.controller.hotels_remaining -= 1
            else:
                self.controller.houses_remaining -= 1

            self.num_houses += 1


    def try_sell_house(self):

        if self.monopolized is False:
            return

        if self.controller.valid_configuration(self.name, selling=True) is True:
            self.controller.record_event(self.owner, f"House sold on {self.name} ({self.num_houses} -> {self.num_houses - 1})")

            self.controller.award_player_money(self.owner, self.house_price // 2)
            self.owner.net_worth -= self.house_price // 2

            self.num_houses -= 1

            if self.num_houses == 5:  # TODO Selling a hotel when no properties are available can cause house count to go negative
                self.controller.houses_remaining -= 4
                self.controller.hotels_remaining += 1
            else:
                self.controller.houses_remaining += 1



class Railroad(Deed):
    def __init__(self, game_controller, card_name):
        super().__init__(game_controller, card_name, "railroad", self.get_rent)


    def get_rent(self, transported=False):
        num_railroads = self.owner.num_railroads_owned

        rent_due = 25 * 2 ** (num_railroads - 1)

        if transported is True:
            rent_due *= 2

        return rent_due


class Utility(Deed):
    def __init__(self, game_controller, card_name):
        super().__init__(game_controller, card_name, "utility", self.get_rent)


    def get_rent(self, dice_roll, transported=False):
        
        if transported is True:
            _, _, dice_roll = self.game_controller.roll_dice()
            return dice_roll * 10
        
        if self.owner.num_utilities_owned == 1:
            return dice_roll * 4
        elif self.owner.num_utilities_owned == 2:
            return dice_roll * 10


class Card:
    def __init__(self, game_controller, card_name: str, card_type: str, card_description: str, action_parameter):
        self.controller = game_controller
        
        self.card_type = card_type

        self.title = card_name
        self.description = card_description

        self.action_parameter = action_parameter


    def take_card_action(self, player):
        self.controller.record_event(player, f"'{self.title}' was drawn")

        if self.card_type == "transport":
            self.transportation_card_drawn(player)
        
        elif self.card_type == "move back":
            self.backwards_move_drawn(player)

        elif self.card_type == "fee":
            self.fee_drawn(player)

        elif self.card_type == "group fee":
            self.group_fee_drawn(player)
        
        elif self.card_type == "property fee":
            self.property_fee_drawn(player)

        elif self.card_type == "gift":
            self.controller.award_player_money(player, self.action_parameter)
        
        elif self.card_type == "jail":
            if self.title == "Go to Jail.":
                self.controller.jail_player(player)
            
            elif self.title == "Get out of Jail free":
                player.get_out_of_jail_cards += 1


    def transportation_card_drawn(self, player):
        destination = self.action_parameter

        if destination == "Utility":
            player_position = player.position

            # If they are on the first chance by the light blues, take them to Electric Company
            if player_position == 7 or player_position == 36:
                self.controller.transport_player(player, 12)

            # If they are on the other community chests, take them to the Water Works
            elif player_position == 22:
                self.controller.transport_player(player, 28)

        elif destination == "Railroad":

            # If the player is on the first chance (light blues), go to Pennsylvania Railroad
            if player.position == 7:
                self.controller.transport_player(player, 15)
            
            # If the player is on the second chance (reds), go to B. & O. Railroad
            elif player.position == 22:
                self.controller.transport_player(player, 25)
            
            # If the player is on the third chance (blues), go to Short Line Railroad
            elif player.position == 36:
                self.controller.transport_player(player, 5)

        else:
            self.controller.transport_player(player, destination)


    def backwards_move_drawn(self, player):
        player_position = player.position
        destination = player_position - 3

        if destination < 0:
            destination += 40

        self.controller.transport_player(player, destination)


    def fee_drawn(self, player):
        amount_due = self.action_parameter

        self.controller.charge_player_money(player, amount_due)


    def group_fee_drawn(self, player):
        game_players = self.controller.players
        amount_collecting = self.action_parameter

        for i_player in game_players.values():
            
            if i_player.bankrupt is True:
                continue

            if player != i_player:

                self.controller.charge_player_money(i_player, amount_collecting)
                self.controller.award_player_money(player, amount_collecting)


    def property_fee_drawn(self, player):
        """
        This function calculates the fee someone would pay when they are required to pay for other properties.
        """
        house_cost, hotel_cost = self.action_parameter[0], self.action_parameter[1]

        all_property_information = self.controller.get_properties()
        player_properties = player.owned_properties

        total_houses, total_hotels = 0, 0
        for property_name in player_properties:
            property_information = all_property_information[property_name]

            if property_information.type != "property":
                continue

            num_houses = property_information.num_houses

            if num_houses == 5:
                total_hotels += 1
            else:
                total_houses += num_houses

        total_charge = total_houses * house_cost + total_hotels * hotel_cost
        self.controller.charge_player_money(player, total_charge)
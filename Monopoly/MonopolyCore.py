from GameInformation import *
from GameClasses import *
from AI_Players import *
from random import randint, shuffle, seed
import sys

from Visualization import *
from toolbox import GameEvent, GameRecord, GameState

"""
This file holds the core classes that run and call other methods to run the whole program.
Note: The FIXME, TODO, and CHANGES SINCE LAST UPDATE are for all of the files in this folder,
not just this file.
"""

# FIXME
#   Figure out why sometimes the prompt_build bot function is causing a runtime error
#   Make improvements to the timing of event recording
# TODO
#   Add a visual to display the dice roll for a game state (could be a little annoying)
#   Improve overall file structuring
#       Implement more objects to increase fragmentation e.g. an auction object
#       Have more methods built into the game controller so the objects just interact with methods rather than by accessing attributes
#       Configure functions and such to be more consistent with taking objects as parameters e.g. update valid configuration to take a property instead of a property name
#   Implement a system to allow you to move to the end of the turn?
#   Implement a system to allow you to move to key game states?
#   Improve the event history display to be scrollable/show all events for the turn (if more than 20)?
#   Implement the ability to trade properties?
#   Handle when a player wants to sell a hotel, but can't if no houses remain in the bank
#   Add a toggle to allow the user to hide and show the property price?

# CHANGES SINCE LAST UDPATE
#   Updated the visualization code to hide the player token during game states where they are bankrupt
#   Added handling to fix a loop caused by trying to build a house when no houses/hotels remain
#   Updated the game state loader to display the property price for properties that have not been purchased

class GameController:
    def __init__(self, num_players: int):

        self.current_turn = 1

        self.board = Board(self)

        self.players = {}

        personality_types = ["aggressive", "passive", "balanced"]
        for player_num in range(1, num_players + 1):
            player_name = "player" + str(player_num)
            personality_type = personality_types[player_num - 1]

            self.players[player_num] = Player(self, player_name, personality_type)

        self.game_states = []

        self.records = {"money": GameRecord(self.get_players()),
                        "properties": GameRecord(self.get_players())}

        # TODO Make actual random turn ordering
        self.turn_order = list(range(1, num_players + 1))
        shuffle(self.turn_order)

        self.houses_remaining = 32
        self.hotels_remaining = 12

        self.events = []
        self.special_events = []

        self.record_game_state()

    def play_game(self):
        """
        This function runs the game loop to play the game and record information.
        """
        while self.is_game_over() is False:
            for player in self.get_players():

                if player.bankrupt is True:
                    self.records["money"].record_data(player, None)
                    self.records["properties"].record_data(player, None)
                    continue

                if self.is_game_over() is True:
                    self.records["money"].record_data(player, player.money)
                    self.records["properties"].record_data(player, len(player.owned_properties))
                    continue

                player.take_turn()

                self.records["money"].record_data(player, player.money)
                self.records["properties"].record_data(player, len(player.owned_properties))

            self.current_turn += 1

            if self.is_game_over() is True:
                winning_players = [player for player in self.get_players() if player.bankrupt is False]

                if len(winning_players) == 1:
                    winning_player = winning_players[0]
                    self.record_event("All", f"{winning_player} wins the game!", special_case=True)
                else:
                    self.record_event("All", "Tie - No winners", special_case=True)

    def is_game_over(self) -> bool:
        total_players = [player for player in self.get_players() if player.bankrupt is False]

        if len(total_players) == 1:
            return True
        
        if self.current_turn > 100:
            return True

        return False

    def get_properties(self) -> dict:
        return self.board.properties
    
    def get_house_counts(self, color: str) -> dict:
        return self.board.get_house_counts(color)

    def get_tile(self, tile_idx: int):
        """
        Returns the tile information from the given index.
        """
        return self.board.get_tile(tile_idx)

    def valid_configuration(self, property: Property, selling=True) -> bool:
        """
        Determines whether the building/selling of a house is valid.\n
        Returns True if valid, False if not.
        """
        property_color = property.set_color
        house_counts = self.get_house_counts(property_color)

        buying = not selling

        if selling is True and property.num_houses == 0:
            if max(house_counts.values()) > 0:
                return False
        elif buying is True and property.num_houses == 5:
            return False

        if selling is True:
            house_counts[property] -= 1
        else:
            house_counts[property] += 1

        max_trial_house_counts = max(house_counts.values())
        min_trial_house_counts = min(house_counts.values())

        if max_trial_house_counts - min_trial_house_counts >= 2:
            return False
        
        return True

    def roll_dice(self) -> tuple:
        """
        Simulates a dice roll.\n
        Returns the first roll, second roll, and their sum.
        """
        d1, d2 = randint(1, 6), randint(1, 6)

        return d1, d2, d1 + d2

    def move_player(self, player, distance: int) -> bool:
        """
        Moves a player a given amount.\n
        Returns the player's jailed status.
        """
        raw_destination_idx = player.position + distance
        destination_idx = (player.position + distance) % 40

        if raw_destination_idx > 40:
            self.passed_go(player)

        tile_visiting = self.get_tile(destination_idx)
        tile_type = tile_visiting.type

        player.position = destination_idx

        tile_parameters = (player,)
        if tile_type == "utility" and tile_visiting.purchased is True:
            tile_parameters = (player, distance)

        tile_visiting.tile_entered(*tile_parameters)

        return player.jailed

    def passed_go(self, player):
        self.record_event(player, "passed go")

        self.award_player_money(player, 200)

    def charge_player_money(self, player, amount_due: int, debtor=None) -> bool:
        """
        This function charges a player money, and handles if they cannot pay or cannot pay yet
        """
        if player.money < amount_due:
            self.record_event(player, f"Insufficient funds {player.money} < {amount_due}")

            if player.net_worth < amount_due:

                self.record_event(player, "player cannot pay. Going bankrupt", special_case=True)
                player.initiate_bankruptcy(debtor)
                return False

            player.decision_maker.prompt_undevelop(amount_due)

            self.record_event(player, f"Now has {player.money}, can make purchase")

        player.money -= amount_due
        player.net_worth -= amount_due

        self.record_event(player, f"Balance: ${player.money + amount_due} -> ${player.money} (-{amount_due})")

        return True

    def award_player_money(self, player, amount_awarded: int):
        player.money += amount_awarded
        player.net_worth += amount_awarded

        self.record_event(player, f"Balance: ${player.money - amount_awarded} -> ${player.money} (+{amount_awarded})")

    def transport_player(self, player, destination: int, earns_go_money: bool=True):
        self.record_event(player, f"Transporting player to {destination}")

        player_location = player.position

        if player_location > destination > 0:
            if earns_go_money is True:
                self.passed_go(player)
        
        player.position = destination

        tile_destination = self.get_tile(destination)
        tile_destination.tile_entered(player)

    def jail_player(self, player):
        self.record_event(player, f"{player.name} was jailed")

        player.jailed = True

        self.transport_player(player, 10, earns_go_money=False)

    def record_event(self, player, message: str, special_case: bool=False):
        current_game_state = len(self.game_states)

        event = GameEvent(player, self.current_turn, current_game_state, message)
        self.events.append(event)

        if special_case:
            self.special_events.append(event)

    def record_game_state(self):
        player_info, property_info = self.board.extract_game_state()
        self.game_states.append(GameState(player_info, property_info))

    def hold_auction(self, property, seller=None):
        def isBiddingComplete() -> bool:
            bidding_players = [status for status in bidding_statuses.values() if status is True]

            if len(bidding_players) == 1:
                return True
            else:
                return False

        def complete_auction():
            self.record_event(current_winner, f"{current_winner} won the action for ${current_bid}")

            if seller is None:
                property.give_ownership(current_winner, current_bid)
            else:
                self.charge_player_money(current_winner, current_bid)
                self.award_player_money(seller, current_bid)
                property.exchange_ownership(new_owner=current_winner)

                
        bidding_statuses = ToolDict({self.players[player_num]: not self.players[player_num].bankrupt for player_num in self.turn_order})

        if seller is not None:
            bidding_statuses.set_value(key=seller, value=False)

        current_bid = 10
        current_winner = bidding_statuses.get_value_key(value=True)

        if isBiddingComplete() is True:
            complete_auction()
            return

        while True:
            for player, player_bidding_status in bidding_statuses.items():

                if player_bidding_status is False:
                    continue

                if player == current_winner:
                    continue

                if player.money < current_bid + 10:
                    bidding_statuses.set_value(key=player, value=False)
                    continue
                
                player_will_bid, player_bid = player.prompt_bid(property, current_bid)

                if player_will_bid is False:
                    bidding_statuses.set_value(player, False)
                    continue

                current_bid = player_bid
                current_winner = player

            if isBiddingComplete() is True:
                complete_auction()
                return

    def get_players(self) -> list:
        return list(self.players.values())

    def get_chance_deck(self) -> list:
        """
        Returns the list containing the cards in the chance deck.
        """
        return self.board.get_chance_deck()

    def get_community_chest_deck(self) -> list:
        return self.board.get_community_chest_deck()

    def get_tile(self, tile_idx: int):
        """
        Returns the game class from the underlying game board relating to the game tile at the passed index.
        """
        return self.board.get_tile(tile_idx)

    def get_houses_remaining(self) -> int:
        return self.houses_remaining

    def get_hotels_remaining(self) -> int:
        return self.hotels_remaining

class Board:
    def __init__(self, game_controller: GameController):
        self.controller = game_controller

        self.board_tiles = {}
        self.properties = {}

        self.chance_deck = []
        self.community_chest_deck = []

        for card_type, deck_building in ((CHANCE_CARDS, self.chance_deck),
                                         (COMMUNITY_CHEST_CARDS, self.community_chest_deck)):

            for card_action_type in card_type:
                cards = card_type[card_action_type]

                for card_information in cards.values():
                    card_name = card_information["name"]
                    card_action_type = card_action_type
                    card_description = card_information["description"]
                    action_paramter = card_information["parameter"]

                    card = Card(self.controller, card_name, card_action_type, card_description, action_paramter)

                    deck_building.append(card)

        shuffle(self.chance_deck)
        shuffle(self.community_chest_deck)

        TYPE_TO_CLASS_MAP = {
            "Go": Go,
            "property": Property,
            "railroad": Railroad,
            "utility": Utility,
            "Chance": Chance,
            "Community Chest": CommunityChest,
            "tax": Tax,
            "Jail": Jail,
            "Go to jail": ToJail,
            "Free Parking": FreeParking
        }

        for tile_number in range(40):
            tile_type = POSITION_TO_TILE_MAPPING[tile_number]["type"]
            tile_name = POSITION_TO_TILE_MAPPING[tile_number]["name"]
            tile_class = TYPE_TO_CLASS_MAP[tile_type]

            class_parameters = (self.controller, tile_name)

            if tile_type == "Chance":
                class_parameters = (self.controller, self.chance_deck, tile_name)

            if tile_type == "Community Chest":
                class_parameters = (self.controller, self.community_chest_deck, tile_name)

            self.board_tiles[tile_number] = tile_class(*class_parameters)

            if tile_type in ("property", "railroad", "utility"):
                self.properties[tile_name] = self.board_tiles[tile_number]

    def get_house_counts(self, set_color: str) -> dict:
        """
        This function creates and returns a dictionary where each key is a property, and each value is how many properties that property has.
        """
        set_names = DEED_NAMES["property"][set_color]
        set_properties = [self.properties[property_name] for property_name in set_names]

        house_counts = {}

        for property in set_properties:
            house_counts[property] = property.num_houses

        return house_counts

    def get_tile(self, tile_idx: int):
        return self.board_tiles[tile_idx]

    def get_chance_deck(self) -> list:
        return self.chance_deck

    def get_community_chest_deck(self) -> list:
        return self.community_chest_deck

    def extract_game_state(self) -> tuple:
        """
        This creates lists containing snapshots of the players and properties to be saved into a game state.
        """
        player_holder, property_holder = [], []
        
        for player in self.controller.get_players():

            # TODO Add the get out of jail free cards, bankrupt status, and maybe net worth
            player_info = {"name": str(player),
                           "position": player.position,
                           "money": player.money,
                           "bankrupt": player.bankrupt}
            
            player_holder.append(player_info)

        for property in self.properties.values():

            property_info = {"name": property.name,
                             "type": property.type,
                             "owner": property.owner,
                             "mortgaged": property.mortgaged}
            
            if property.type == "property":
                property_info["num_houses"] = property.num_houses

            property_holder.append(property_info)
        
        return player_holder, property_holder

    def get_tile(self, tile_idx: int):
        """
        Returns the game class relating to the game tile at the passed index.
        """
        return list(self.board_tiles.values())[tile_idx]


class Player:
    def __init__(self, game_controller: GameController, name: str, personality_type: str=""):
        self.controller = game_controller

        self.name = name
        self.bankrupt = False

        self.personality_type = personality_type
        self.decision_maker = AggressiveBot(self.controller, self, personality_type)

        self.money = 1500
        self.net_worth = self.money

        self.position = 0

        self.owned_properties = []  # Will contain strings of names of the properties the player owns
        self.num_railroads_owned = 0
        self.num_utilities_owned = 0

        self.jailed = False
        self.get_out_of_jail_cards = 0
        self.turns_in_jail = 0

    def take_turn(self):
        def gets_extra_turn(d1, d2, doubles_rolled) -> tuple:
            move_denied = False

            if d1 == d2:
                doubles_rolled += 1
                self.controller.record_event(self, f"Rolled doubles ({doubles_rolled})")

                if doubles_rolled == 3:
                    self.controller.record_event(self, "Third double rolled")
                    self.controller.jail_player(self)
                    move_denied = True
                
                return True, move_denied, doubles_rolled # The players gets another move unless they have rolled 3 doubles
            
            return False, move_denied, doubles_rolled  # The player does not get another move, but gets to take their turn

        turn_complete = False
        doubles_rolled = 0

        while turn_complete is False:
            
            d1, d2, dice_sum = self.controller.roll_dice()
            self.controller.record_event(self, f"Rolled {dice_sum} ({d1}, {d2})")

            if self.jailed is True:

                wants_to_leave = self.prompt_bail()
                
                if self.turns_in_jail == 2:

                    if self.get_out_of_jail_cards > 0:
                        self.use_get_out_of_jail_card()
                    else:
                        self.pay_bail()
                
                elif wants_to_leave is True:

                    if self.get_out_of_jail_cards > 0:
                        self.use_get_out_of_jail_card()
                    else:
                        self.pay_bail()

                elif d1 == d2:
                    self.jailed = False

            has_extra_turn, move_denied, doubles_rolled = gets_extra_turn(d1, d2, doubles_rolled)
            
            if move_denied:
                turn_complete = True
                self.controller.record_event(self, "Jailed due to triple doubles, cannot take turn")
                continue
            
            if self.jailed:
                turn_complete = True
                self.controller.record_event(self, "Was jailed, cannot take turn")
                continue

            turn_force_stopped = self.controller.move_player(self, dice_sum)

            self.controller.record_game_state()

            if self.bankrupt is True:
                turn_complete = True
                self.controller.record_event(self, "Went bankrupt, turn is over")
                continue

            if has_extra_turn is False:
                turn_complete = True
                self.controller.record_event(self, "Did not roll doubles, moving is over")
                continue

            if turn_force_stopped is True:
                turn_complete = True
                self.controller.record_event(self, "Was jailed during turn, cannot take another turn")
                continue

        if self.bankrupt is False:
            self.controller.record_event(self, "Considering building properties")
            self.decision_maker.prompt_develop()
            self.decision_maker.prompt_unmortgage()
            # TODO Give time to trade
        
        self.controller.record_game_state()

    def initiate_bankruptcy(self, debtor):
        player_properties = self.get_properties()

        self.bankrupt = True

        if debtor is not None:
            player_funds = self.money

            self.controller.charge_player_money(self, player_funds)
            self.controller.award_player_money(debtor, player_funds)

            for property in player_properties:
                property.exchange_ownership(debtor)

        else:
            self.controller.record_event(self, "Auction started")
            for property in player_properties:
                self.controller.hold_auction(property, seller=self)
    
    def get_properties(self) -> list:
        """
        Returns a list of the Property classes for each property the player owns.
        """
        all_properties = self.controller.get_properties()
        owned_properties = self.owned_properties

        player_properties = [all_properties[property_name] for property_name in owned_properties]

        return player_properties

    def pay_bail(self):
        self.controller.record_event(self, "Paying bail")

        self.controller.charge_player_money(self, 50)
        self.jailed = False

    def use_get_out_of_jail_card(self) -> None:
        """
        This function represents the player using a get out of jail free card and adjusts the attributes accordingly.
        """
        self.controller.record_event(self, "Using get out of jail free card")

        self.get_out_of_jail_cards -= 1
        self.jailed = False

    def prompt_purchase(self, property: Property) -> bool:
        """
        Prompts the player to see if they would like to purchase the passed property.
        """
        return self.decision_maker.prompt_purchase(property)

    def prompt_develop(self):
        """
        Prompt's the player to develop properties.
        """
        self.decision_maker.prompt_develop()

    def prompt_undevelop(self, money_due: int):
        """
        Prompts the player to undevelop properties to generate money to fund an outstanding debt.
        """
        self.decision_maker.prompt_undevelop(money_due)

    def prompt_bail(self) -> bool:
        """
        Returns a boolean representing whether or not the player wants to leave jail.
        """
        return self.decision_maker.prompt_bail()

    def prompt_bid(self, property: Property, current_bid: int) -> tuple:
        """
        Calls the underlying bot's prompt bid function.
        Returns a tuple of shape (bool, int | None).
        The boolean represents whether the bot will bid, and what the bot will bid as an integer, or None if the bot won't bid.
        """
        return self.decision_maker.prompt_bid(property, current_bid)

    def __str__(self):
        return self.personality_type[0].upper()



num_players = 3

seed(4)

game = GameController(num_players=num_players)
game.play_game()

# desired_error = ValueError

# try:
#     for current_seed in (range(100)):
#         seed(current_seed)

#         game = GameController(num_players=num_players)


#     # Having the players take turns
#         game.play_game()

# except desired_error:
#     print(current_seed)
#     sys.exit()

for event in game.special_events:
    event.print_message()

# for event in game.events:
    # event.print_message()

# graph_player_data(game.players, player_props, hold_priority=False)


# display_property_owners(game.get_properties())

interface = Interface(game.game_states, game.events, game.special_events)
interface.load_game_state()
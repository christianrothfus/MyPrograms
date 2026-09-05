from GameInformation import *
from GameClasses import *
from AI_Players import *
from random import randint, shuffle

from Visualization import *
from toolbox import GameEvent, GameRecord, GameState

"""
This file holds the core classes that run and call other methods to run the whole program.
"""

class GameController:
    def __init__(self, num_players):

        self.current_turn = 1

        self.board = Board(self)

        self.players = {}
        for player_num in range(1, num_players + 1):
            personality_types = ["aggressive", "passive", "balanced"]
            self.players[player_num] = Player(self, self.board, "player" + str(player_num), "bot", personality_types[player_num - 1])

        self.game_states = []

        self.records = {"money": GameRecord(self.players.values()),
                        "properties": GameRecord(self.players.values())}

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
            for player in self.players.values():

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

            # self.record_game_state()

            self.current_turn += 1

            if self.is_game_over() is True:
                winning_players = [player for player in self.players.values() if player.bankrupt is False]

                if len(winning_players) == 1:
                    winning_player = winning_players[0]
                    self.record_event("All", f"{winning_player} wins the game!", special_case=True)
                else:
                    self.record_event("All", "Tie - No winners", special_case=True)

        

        # for record in self.records.values():
            # graph_player_data(record.keys(), record.values(), hold_priority=False)


    def is_game_over(self) -> bool:
        total_players = [player for player in self.players.values() if player.bankrupt is False]

        if len(total_players) == 1:
            return True
        
        if self.current_turn > 150:
            return True

        return False


    def get_properties(self) -> dict:
        return self.board.properties
    

    def get_house_counts(self, color: str) -> dict:
        return self.board.get_house_counts(color)


    def valid_configuration(self, property_name: str, selling=True) -> bool:
        """
        Determines whether the building/selling of a house is valid.\n
        Returns True if valid, False if not.
        """
        properties = self.get_properties()
        property = properties[property_name]

        property_color = property.set_color
        house_counts = self.get_house_counts(property_color)

        if selling is True and property.num_houses == 0:
            if max(house_counts.values()) > 0:
                return False
        elif selling is False and property.num_houses == 5:
            return False

        if selling is True:
            house_counts[property_name] -= 1
        else:
            house_counts[property_name] += 1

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

        tile_visiting = self.board.board_tiles[destination_idx]
        tile_type = tile_visiting.type

        player.position = destination_idx

        tile_parameters = (player,)
        if tile_type == "utility" and tile_visiting.purchased is True:
            tile_parameters = (player, distance)

        self.board.board_tiles[destination_idx].tile_entered(*tile_parameters)

        return player.jailed


    def passed_go(self, player):
        self.record_event(player, "passed go")

        self.award_player_money(player, 200)


    def charge_player_money(self, player, amount_due: int, debtor=None):
        """
        This function charges a player money, and handles if they cannot pay or cannot pay yet
        """
        if player.money < amount_due:
            self.record_event(player, f"Insufficient funds {player.money} < {amount_due}")

            if player.net_worth < amount_due:

                self.record_event(player, "player cannot pay. Going bankrupt", special_case=True)
                player.initiate_bankruptcy(debtor)
                return False

            try:
                player.decision_maker.prompt_sale(amount_due)
            except KeyboardInterrupt:
                for property in self.get_properties().values():
                    if property.type == "property":
                        print(f"{property.owner} - {property.name} - {property.num_houses} - {property.mortgaged}")

                import sys
                sys.exit()

            self.record_event(player, f"Now has {player.money}, can make purchase")

        player.money -= amount_due
        player.net_worth -= amount_due

        self.record_event(player, f"Charged {amount_due}")
        self.record_event(player, f"Balance: ${player.money + amount_due} -> ${player.money}")

        if player.money < 0:
            raise Exception("Player has negative money. Something needs fixed!")


    def award_player_money(self, player, amount_awarded: int):
        player.money += amount_awarded
        player.net_worth += amount_awarded

        self.record_event(player, f"Awarded {amount_awarded}")
        self.record_event(player, f"Balance: ${player.money - amount_awarded} -> ${player.money}")


    def transport_player(self, player, destination, earns_go_money: bool=True):
        self.record_event(player, f"Transporting player to {destination}")

        player_location = player.position

        if player_location > destination > 0:
            if earns_go_money is True:
                self.passed_go(player)
        
        player.position = destination
        self.board.board_tiles[destination].tile_entered(player)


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


class Board:
    def __init__(self, game_controller):
        self.controller = game_controller

        self.board_tiles = {}
        self.properties = {}

        self.chance_deck = []
        self.community_chance_deck = []

        for card_type in CHANCE_CARDS, COMMUNITY_CHEST_CARDS:

            if card_type == CHANCE_CARDS:
                deck_building = self.chance_deck
            elif card_type == COMMUNITY_CHEST_CARDS:
                deck_building = self.community_chance_deck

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
        shuffle(self.community_chance_deck)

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

        for tile_number in POSITION_TO_TILE_MAPPING:
            tile_type = POSITION_TO_TILE_MAPPING[tile_number]["type"]
            tile_name = POSITION_TO_TILE_MAPPING[tile_number]["name"]
            tile_class = TYPE_TO_CLASS_MAP[tile_type]

            class_parameters = (self.controller, tile_name)
            self.board_tiles[tile_number] = tile_class(*class_parameters)

            if tile_type in ("property", "railroad", "utility"):
                self.properties[tile_name] = self.board_tiles[tile_number]


    def get_house_counts(self, set_color: str) -> dict:
        set_names = DEED_NAMES["property"][set_color]

        house_counts = {}

        for property_name in set_names:
            property_house_count = self.properties[property_name].num_houses

            house_counts[property_name] = property_house_count

        return house_counts


    def extract_game_state(self) -> tuple:
        """
        This creates lists containing snapshots of the players and properties to be saved into a game state.
        """
        player_holder, property_holder = [], []
        
        for player in self.controller.players.values():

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
    

class Player:
    def __init__(self, game_controller, game_board, name: str, player_type: str="player", personality_type: str=""):
        self.controller = game_controller
        self.game_board = game_board

        self.name = name
        self.bankrupt = False

        self.decision_maker = None
        self.player_type = player_type
        if self.player_type == "bot":
            self.decision_maker = SimpleBot(self.controller, self, personality_type)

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
                
                # paying_bail = prompt_bail()  TODO Needs to figure out if the player wants to leave jail

                if self.get_out_of_jail_cards > 0:
                    self.use_get_out_of_jail_card()

                elif self.money >= 50:
                    paying_bail = self.prompt_bail()

                    if paying_bail:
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

            # self.controller.record_game_state()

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
            self.decision_maker.prompt_build()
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
            raise Exception("Bankruptcy caused by non-rent source, cannot currently be handled.")
            for property in player_properties:
                auction_winner, auction_price = property.auction_property()
                
                property.exchange_ownership(auction_winner)

                self.controller.charge_player_money(auction_winner, auction_price)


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
        self.controller.record_event(self, "Using get out of jail free card")

        self.get_out_of_jail_cards -= 1
        self.jailed = False


    def prompt_purchase(self, property) -> bool:
        if self.player_type == "bot":
            will_purchase = self.decision_maker.prompt_purchase(property)
        else:
            pass  # TODO Let the player choose whether or not to buy the property

        return will_purchase


    def prompt_bail(self) -> bool:
        if self.player_type == "bot":
            will_pay = self.decision_maker.prompt_bail()
            return will_pay
        else:
            pass  # TODO Let the player choose whether or not to pay bail


    def __str__(self):
        if self.player_type == "player":
            return self.name
        elif self.player_type == "bot":
            personality = self.decision_maker.personality
            return personality[0].upper()



num_players = 3

game = GameController(num_players=num_players)

# Having the players take turns
game.play_game()

for event in game.special_events:
    event.print_message()

# for event in game.events:
    # event.print_message()

# graph_player_data(game.players, player_props, hold_priority=False)


# display_property_owners(game.get_properties())

interface = Interface(game.game_states, game.events, game.special_events)
interface.load_game_state()
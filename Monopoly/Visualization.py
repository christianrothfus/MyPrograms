import matplotlib.pyplot as plt
import tkinter as tk
from GameInformation import DEED_INFORMATION, DEED_NAMES, POSITION_TO_TILE_MAPPING, DEED_TO_POSITION_MAPPING
from tktoolbox import *


class Interface:
    def __init__(self, game_states: list, all_events: list, special_events: list):

        self.window = None

        self.game_states = game_states
        self.active_state = 0
        self.total_states = len(self.game_states)

        self.all_events = all_events
        self.special_events = special_events

        self.token_positions = { "bottom": [(0.15, 0.45), (0.50, 0.45), (0.15, 0.70), (0.50, 0.70)],
                                 "left"  : [(0.05, 0.10), (0.30, 0.10), (0.05, 0.50), (0.30, 0.50)],
                                 "top"   : [(0.15, 0.05), (0.50, 0.05), (0.15, 0.30), (0.50, 0.30)],
                                 "right" : [(0.45, 0.10), (0.70, 0.10), (0.45, 0.50), (0.70, 0.50)],
                                 "corner": [(0.10, 0.10), (0.50, 0.10), (0.10, 0.50), (0.50, 0.50)]}
        self.token_dimensions = {"bottom": (0.35, 0.25),
                                 "left"  : (0.25, 0.40),
                                 "top"   : (0.35, 0.25),
                                 "right" : (0.25, 0.40),
                                 "corner": (0.40, 0.40)}
        self.player_tokens = dict()

        # A dictionary to put the tool objects for accessibilty after initialization
        self.tool_objects = {}

        self.initialize_interface()

    def initialize_interface(self):
        self.window = tk.Tk()
        self.window.config(bg="black")
        self.window.state("zoomed")

        self.initialize_board()
        self.initialize_tools()
        self.load_game_state()

        self.window.mainloop()

    def initialize_board(self):
        """
        This function creates the central visual of game tiles.
        """
        board_frame = Frame(self.window, 0.2, 0.1, 0.6, 0.8)
        self.tiles = []

        corner_size = 3/26
        tile_width = (1 - 2 * corner_size) / 9
        tile_height = corner_size

        tile_number = 0
        for side_idx in range(4):

            anchor_information  = ( (1 - corner_size, 1 - corner_size   , -tile_width   , 0             ),
                                    (0              , 1 - corner_size   , 0             , -tile_width   ),
                                    (0              , 0                 , tile_width    , 0             ), 
                                    (1 - corner_size, 0                 , 0             , tile_width    ))

            frame_information   = ( (0.0   , 0.0   , 1.0   , 0.4   ), 
                                    (0.6   , 0.0   , 0.4   , 1.0   ),
                                    (0.0   , 0.6   , 1.0   , 0.4   ), 
                                    (0.0   , 0.0   , 0.4   , 1.0   ))
            
            # These define the different starting anchors for the game board when building each of the sides
            root_x, root_y, iter_x, iter_y = anchor_information[side_idx]
            
            # These define the relative dimensions of the color bars that go on each tile
            frame_x, frame_y, frame_width, frame_height = frame_information[side_idx]

            x, y = root_x, root_y

            corner_tile = Frame(board_frame.object, x, y, corner_size, corner_size)
            corner_tile.recolor("gray")

            self.tiles.append(corner_tile)
            tile_number += 1

            if side_idx == 0:
                x -= tile_width
            elif side_idx == 1:
                y -= tile_width
            elif side_idx == 2:
                x += corner_size
            elif side_idx == 3:
                y += corner_size

            if side_idx % 2 == 0:
                tile_x_length, tile_y_length = tile_width, tile_height
            elif side_idx % 2 == 1:
                tile_x_length, tile_y_length = tile_height, tile_width

            # This loop builds the tiles between the corners
            for _ in range(9):
                tile_building = Frame(board_frame.object, x, y, tile_x_length, tile_y_length)
                self.tiles.append(tile_building)

                tile_info = POSITION_TO_TILE_MAPPING[tile_number]
                tile_type = tile_info["type"]
                tile_name = tile_info["name"]

                if tile_type in ("property", "railroad", "utility"):
                    deed_name = tile_info["name"]

                    property_info = DEED_INFORMATION[tile_type][deed_name]
                    property_color = property_info["set color"]

                    tile_color_label = Button(tile_building.object, f"", frame_x, frame_y, frame_width, frame_height)
                    tile_color_label.assign_command(lambda x=tile_number: self.load_deed_card(x))
                    tile_color_label.set_border(0)

                    tile_building.children.append(tile_color_label)
                    tile_color_label.recolor(property_color)

                    if property_color in ("brown", "black", "blue", "green"):
                        tile_color_label.recolor_text("white")
                
                else:
                    tile_color_label = Label(tile_building.object, tile_name)
                    tile_color_label.recolor("pink")
                    
                    tile_building.children.append(tile_color_label)
                    
                x += iter_x
                y += iter_y
                tile_number += 1

    def initialize_tools(self):
        """
        This function initializes the buttons and labels that are used in the game visualization.
        """
        self.initialize_state_objects()
        self.initialize_event_objects()
        self.initialize_deed_card_objects()
        self.initialize_player_objects()

    def initialize_state_objects(self):
        state_label = Label(self.window, f"State {self.active_state + 1} / {self.total_states}", 0.05, 0.1, 0.1, 0.05)
        state_label.set_font("Times New Roman", 16)

        go_to_state_entry = Entry(self.window, "Hello", 0.05, 0.225, 0.1, 0.05)
        go_to_state_entry.set_text("Input a state number to go to")
        go_to_state_entry.set_font("Times New Roman", 10)

        go_to_state_button = Button(self.window, "Go to selected state", 0.05, 0.275, 0.1, 0.05)
        go_to_state_button.assign_command(self.load_entry_game_state)
        go_to_state_button.set_font("Times New Roman", 13)

        state_incrementer = Button(self.window, "Increment\nState", 0.1, 0.155, 0.05, 0.05)
        state_incrementer.assign_command(self.increment_game_state)
        state_incrementer.set_font("Times New Roman", 13)

        state_decrementer = Button(self.window, "Decrement\nState", 0.05, 0.155, 0.05, 0.05)
        state_decrementer.assign_command(self.decrement_game_state)
        state_decrementer.set_font("Times New Roman", 13)

        self.tool_objects["state label"] = state_label
        self.tool_objects["state incrementer"] = state_incrementer
        self.tool_objects["state decrementer"] = state_decrementer

        self.tool_objects["go to state entry"] = go_to_state_entry
        self.tool_objects["go to state button"] = go_to_state_button

    def initialize_event_objects(self):
        event_history_outer_frame = Frame(self.window, 0.825, 0.1, 0.15, 0.8)
        event_history_inner_frames = [Frame(event_history_outer_frame.object, 0, i/20, 1, 0.05) for i in range(20)]
        event_history_displays = [Label(event_history_inner_frames[i].object, "") for i in range(20)]

        for frame in event_history_inner_frames:
            frame.recolor("black")
            frame.set_border(1)

        for event_distplay in event_history_displays:
            event_distplay.set_font("Arial", 12)

        self.window.update()
        window_size = self.window.winfo_width()
        text_length = int(window_size * 0.15)

        for label in event_history_displays:
            label.justify("left")
            label.anchor("w")
            label.wrap_text(text_length)

        self.tool_objects["event history outer frame"] = event_history_outer_frame
        self.tool_objects["event history inner frames"] = event_history_inner_frames
        self.tool_objects["event history displays"] = event_history_displays

    def initialize_deed_card_objects(self):
        """
        This function creates the objects that display information about a selected property.
        It creates objects that display the property's color, rent, etc.
        """
        deed_frame = Frame(self.window, 0.025, 0.6, 0.15, 0.3)
        deed_color_label = Label(deed_frame.object, "", 0, 0, 1, 0.2)
        deed_info_frames = [Frame(deed_frame.object, 0, 0.2 + i * 0.8/9, 1, 0.8/9) for i in range(9)]
        deed_info_labels = [Label(deed_info_frames[i].object, "") for i in range(9)]

        deed_frame.set_border(2)

        deed_color_label.set_font("Times New Roman", 15)

        for frame in deed_info_frames:
            frame.recolor("black")
            frame.set_border(1)

        for label in deed_info_labels:
            label.anchor("w")
            label.set_font("Arial", 14)

        self.tool_objects["deed card"] = deed_frame
        self.tool_objects["deed card color"] = deed_color_label
        self.tool_objects["deed info frames"] = deed_info_frames
        self.tool_objects["deed info labels"] = deed_info_labels

    def initialize_player_objects(self):
        """
        This function creates the objects that display player information.
        Specifically, it creates a token for each player that shows their position, as well as a label that displays their funds.
        """
        fund_displays = dict()

        players = self.game_states[0].players
        for player_idx in range(len(players)):
            player_name = players[player_idx]["name"]

            player_side = "bottom"

            token_position = self.token_positions[player_side][player_idx]
            token_x, token_y = token_position[0], token_position[1]

            token_dimensions = self.token_dimensions[player_side]
            token_w, token_h = token_dimensions[0], token_dimensions[1]

            token_frame = Frame(self.tiles[0].object, token_x, token_y, token_w, token_h)

            player_token = Label(token_frame.object, "")

            fund_display_x, fund_display_y = 0.05, 0.375 + 0.075 * player_idx
            player_bank_value = players[player_idx]["money"]

            player_fund_display = Label(self.window, f"{player_name}: ${player_bank_value}", fund_display_x, fund_display_y, 0.1, 0.05)
            player_fund_display.set_font("Times New Roman", 16)

            self.player_tokens[player_name] = token_frame, player_token
            fund_displays[player_name] = player_fund_display

        self.tool_objects["fund displays"] = fund_displays

    def load_deed_card(self, tile_number: int):
        """
        This function takes a tile number and loads the property information at the given tile number.
        This function will break if a bad tile_number is passed, but it is not currently possible for a bad number to be passed.
        """
        tile_info = POSITION_TO_TILE_MAPPING[tile_number]
        deed_type = tile_info["type"]
        deed_name = tile_info["name"]

        deed_info = DEED_INFORMATION[deed_type][deed_name]
        deed_color = deed_info["set color"]
        mortgage_value = deed_info["price"] // 2

        deed_card = self.tool_objects["deed card color"]
        deed_info_labels = self.tool_objects["deed info labels"]

        deed_card.recolor(deed_color)
        deed_card.retitle(deed_name)

        if deed_color in ("brown", "black", "blue", "green"):
            deed_card.recolor_text("white")
        else:
            deed_card.recolor_text("black")

        if deed_type == "property":
            rent_values = deed_info["rent"]

            house_price = deed_info["house price"]

            label_texts = [ f"Rent: {rent_values[0]}",
                            f"With color set: {rent_values[0] * 2}",
                            f"1 House: {rent_values[1]}",
                            f"2 Houses: {rent_values[2]}",
                            f"3 Houses: {rent_values[3]}",
                            f"4 Houses: {rent_values[4]}",
                            f"Hotel: {rent_values[5]}",
                            f"House Price: {house_price}",
                            f"Mortgage Value: {mortgage_value}"  ]

        elif deed_type == "railroad":

            label_texts = [ f"",
                            f"1 Railroad: 25",
                            f"2 Railroads: 50",
                            f"3 Railroads: 100",
                            f"4 Railroads: 200",
                            f"",
                            f"",
                            f"",
                            f"Mortgage Value: {mortgage_value}"  ]

        elif deed_type == "utility":

            label_texts = [ f"",
                            f"1 Utility: 4 * Dice Roll",
                            f"2 Utilities: 10 * Dice Roll",
                            f"",
                            f"",
                            f"",
                            f"",
                            f"",
                            f"Mortgage Value: {mortgage_value}"]

        for label_idx in range(9):
            current_label_text = label_texts[label_idx]
            deed_info_labels[label_idx].retitle(current_label_text)
    
    def increment_game_state(self):
        """
        This function increments the game state and then loads it to the display
        """
        self.active_state += 1

        if self.active_state >= self.total_states:
            self.active_state = 0

        self.load_game_state()

    def decrement_game_state(self):
        """
        This function decrements the game state and then loads it to the display
        """
        self.active_state -= 1

        if self.active_state < 0:
            self.active_state = self.total_states - 1

        self.load_game_state()

    def update_state_label(self):
        """
        This function updates the label that displays which of the game states we are viewing.
        """
        self.tool_objects["state label"].retitle(f"State {self.active_state + 1} / {self.total_states}")

    def load_game_state(self):
        """
        This function takes a game state and loads the information to the display interface.
        """
        self.update_state_label()

        game_state = self.game_states[self.active_state]

        def apply_tile_title(deed_name: str, title_text: str):
            """
            This local function takes a deed name and applies the passed text to the object displaying the text
            """
            tile_location = DEED_TO_POSITION_MAPPING[deed_name]
            self.tiles[tile_location].children[0].retitle(title_text)

        for player_idx in range(len(self.player_tokens)):
            self.move_player_token(player_idx, game_state)
            self.update_fund_displays(player_idx, game_state)

        state_events = [state for state in self.all_events if state.game_state_number == self.active_state]
        event_displays = self.tool_objects["event history displays"]

        if len(state_events) > 20:
            print("WARNING -- More than 20 events loaded, cannot display all events.")

        for event_idx in range(20):

            event_displays[event_idx].retitle("")  # Clearing the title to unload prior events

            if event_idx >= len(state_events):
                continue
            
            event = state_events[event_idx]
            event_message = event.get_message()

            event_displays[event_idx].retitle(event_message)

        for deed in game_state.properties:
            deed_name = deed["name"]
            deed_type = deed["type"]

            tile_text = ""

            if deed["owner"] is None:
                deed_cost = DEED_INFORMATION[deed_type][deed_name]["price"]
                tile_text = f"${deed_cost}"
                continue

            tile_text = str(deed["owner"])

            if deed["mortgaged"] is True:
                tile_text = f"{str(deed["owner"])} - X"
                apply_tile_title(deed_name, tile_text)
                continue

            if deed["type"] != "property":
                apply_tile_title(deed_name, tile_text)
                continue

            if deed["num_houses"] > 0:
                tile_text = f"{deed["owner"]} - {deed["num_houses"]}"

            apply_tile_title(deed_name, tile_text)

    def load_entry_game_state(self):
        entry_input = self.tool_objects["go to state entry"].get_text()

        try:
            state_input = int(entry_input)
        except ValueError:
            return

        self.active_state = state_input - 1

        self.load_game_state()

    def move_player_token(self, player_idx: int, new_game_state):
        """
        This function moves each player's location to the correct position.
        """
        player_info = new_game_state.players[player_idx]
        player_name = player_info["name"]
        player_position = player_info["position"]
        player_bankrupt = player_info["bankrupt"]

        old_frame, old_token = self.player_tokens[player_name]
        old_token.delete()
        old_frame.delete()

        if player_bankrupt is True:
            return

        if player_position % 10 == 0:
            player_side_idx = 4
        else:
            player_side_idx = player_position // 10

        player_side = ["bottom", "left", "top", "right", "corner"][player_side_idx]

        token_position = self.token_positions[player_side][player_idx]
        token_x, token_y = token_position[0], token_position[1]

        token_dimensions = self.token_dimensions[player_side]
        token_w, token_h = token_dimensions[0], token_dimensions[1]

        new_frame = Frame(self.tiles[player_position].object, token_x, token_y, token_w, token_h)
        new_token = Label(new_frame.object, player_name)

        new_frame.recolor("red")
        new_frame.set_border(3)

        self.player_tokens[player_name] = new_frame, new_token

    def update_fund_displays(self, player_idx: int, new_game_state):
        player_info = new_game_state.players[player_idx]
        player_name = player_info["name"]
        player_money = player_info["money"]
        player_bankrupt_status = player_info["bankrupt"]

        player_funds_display = self.tool_objects["fund displays"][player_name]

        if player_bankrupt_status is False:
            player_funds_display.retitle(f"{player_name}: ${player_money}")

        else:
            player_funds_display.retitle(f"{player_name}: Bankrupt")

# TODO Build functionality for slicing using the idx parameters
def graph_player_data(players: list, player_data: list | tuple, start_idx: int=0, end_idx: int=-1, hold_priority: bool=False):
    """
    Creates a line graph for the given data for each player through time
    """    
    
    turns_played = len(player_data[0])
    # max_turns_played = max(turns_played)

    time_steps = range(1, turns_played + 1)
    total_players = len(players)

    player_labels = [player for player in players]

    plt.figure()

    for idx in range(total_players):
        
        plt.plot(time_steps, player_data[idx], label=player_labels[idx])
    
    plt.legend()
    plt.show(block=hold_priority)

def display_property_owners(properties: dict):
    """
    Creates a tkinter window that displays property information.
    """
    window = tk.Tk()
    window.config(bg="black")
    # window.attributes('-fullscreen', True)


    color_frames = []

    spacing = 0.005

    font = ("Arial", 24, "bold")

    # Displaying the properties
    for row_idx, color in enumerate(DEED_NAMES["property"]):

        set_names = DEED_NAMES["property"][color]
        set_count = len(set_names)

        row_width = set_count / 8
        row_height = 1 / 8 - 2 * spacing
        x_pos = (0.5 - row_width) / 2
        y_pos = row_idx / 8 + spacing
        dims = (x_pos, y_pos, row_width, row_height)

        row_frame = Frame(window, *dims, kwargs={"bd": 0, "bg": "Pink"})
        color_frames.append(row_frame.object)

        if properties[set_names[0]].monopolized is True:
            row_frame.set_border(10)

        for col_idx, name in enumerate(set_names):
            property = properties[name]
            owner = property.owner

            x_pos = col_idx/set_count
            y_pos = 0
            label_width = 1 / set_count
            label_height = 1
            dims = (x_pos, y_pos, label_width, label_height)

            label_text = str(owner) + f" ({property.num_houses})"
            if property.mortgaged is True:
                label_text = str(owner) + " - X"

            label_frame = Frame(color_frames[-1], *dims, {"bd": 2, "bg": "white"})
            Label(label_frame.object, label_text, kwargs={"bg": color, "font": font})

    # Displaying the railroads
    row_frame = Frame(window, 0.5 + spacing, 0 + spacing, 0.5 - 2 * spacing, 1/8 - 2 * spacing, kwargs={"bd": 0, "bg": "Pink"})
    color_frames.append(row_frame.object)

    if properties[DEED_NAMES["railroad"]["black"][0]].monopolized is True:
        row_frame.set_border(10)

    for col_idx, name in enumerate(DEED_NAMES["railroad"]["black"]):
        railroad = properties[name]
        owner = railroad.owner

        x_pos = col_idx / 4
        y_pos = 0
        label_width = 1 / 4
        label_height = 1
        dims = (x_pos, y_pos, label_width, label_height)

        label_text = owner
        if railroad.mortgaged is True:
            label_text = str(owner) + " - X"

        label_frame = Frame(color_frames[-1], col_idx / 4, 0, 1/4, 1, {"bd": 1, "bg": "white"})
        Label(label_frame.object, label_text, kwargs={"bg": "black", "fg": "white", "font": font})

    # Displaying the utilities
    row_frame = Frame(window, 0.5 + 1/8 + spacing, 1/8 + spacing, 0.5 - 2/8 - 2 * spacing, 1/8 - 2 * spacing, kwargs={"bd": 0, "bg": "Pink"})
    color_frames.append(row_frame.object)

    if properties[DEED_NAMES["utility"]["white"][0]].monopolized is True:
        row_frame.set_border(10)

    for col_idx, name in enumerate(DEED_NAMES["utility"]["white"]):
        railroad_info = properties[name]
        owner = railroad_info.owner

        x_pos = col_idx / 2
        y_pos = 0
        label_width = 1 / 2
        label_height = 1
        dims = (x_pos, y_pos, label_width, label_height)

        label_frame = Frame(color_frames[-1], *dims, {"bd": 1, "bg": "black"})
        Label(label_frame.object, owner, kwargs={"bg": "white", "fg": "black", "font": font})

        
    
    window.mainloop()
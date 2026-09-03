import SudokuToolbox as ST
import TKToolbox as TKT
import tkinter
from functools import partial


# Functionality things
# TODO Refresh everything to be (more) OOP based?
# TODO Check for sets of cells that have the same possible values (even if the cells are elsewhere in the quadrant/cardinal)
# TODO Add a clear tile button that resets the value and starting tile status for a specific tile
# TODO Add an undo function
# TODO When looking at the PVs, ensure that clicking a function updates the PVs showing (going to board view and returning works)

# QOL things
# TODO Add a way to see the order steps were taken and such (maybe)


class Tile:
    def __init__(self):
        self.value = 0
        self.possible_values = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        self.starting_value = False
        
        self.button = None
        self.pv_frame = None
        self.pv_labels = []

        self.copy = False

    def take_values(self, passed_tile):
        """
        This function takes the relevant values from a passed tile and sets it's values to that tile's values
        """

        self.value = passed_tile.value
        self.possible_values = passed_tile.possible_values.copy()

        self.copy = True


    def set_base_value(self):
        self.button.config(bg="light gray", fg="black")



class Game:
    def __init__(self):
        self.board = [[Tile() for _ in range(9)] for _ in range(9)]
        
        self.game_over = False
        
        self.selected_button = None
        self.showing_buttons = True
        self.showing_values = True
        
        self.filtered_numbers = []

    def tne_solve(self):
        """
        This function solves the puzzle using trial and error.
        """
        
        # Loading the board from the values in the tkinter UI
        for row in range(9):
            for col in range(9):
                ST.enter_value(self.board, (row, col), self.board[row][col].value, base_numbers=True)

        # Resetting any temporary UI visuals
        if self.selected_button is not None:
            row, col = self.selected_button[0], self.selected_button[1]
            selected_tile = self.board[row][col]

            if selected_tile.starting_value is True:
                selected_tile.button.config(bg="light gray", fg="black")
            else:
                selected_tile.button.config(bg="white", fg="black")

        self.selected_button = None

        # Solving the puzzle
        iterations = 0  # A check just to make sure the loop ends
        while not self.game_over and iterations < 100:
            iterations += 1
            
            ST.trial_and_error(self, Tile)  # Removing possible values where relevant
            ST.check_tile_values(self.board)  # Inputting values

            self.game_over, _ = ST.isGameOver(self.board)  # Checking if the game is over

        unfilter_pvs()  # Updating the UI

    def regular_solve(self):
        """
        This function uses more practical solving methods (like a person would) and does trial and error if necessary.
        """

        # Loading the board from the values in the tkinter UI
        for row in range(9):
            for col in range(9):
                ST.enter_value(self.board, (row, col), self.board[row][col].value, base_numbers=True)

        # Clearing all temporary changes to the UI
        if self.selected_button is not None:
            row, col = self.selected_button[0], self.selected_button[1]
            selected_tile = self.board[row][col]

            if selected_tile.starting_value is True:
                selected_tile.button.config(bg="light gray", fg="black")
            else:
                selected_tile.button.config(bg="white", fg="black")

        self.selected_button = None

        check_functions = [ST.check_cardinal_values, ST.check_quadrant_values, ST.check_tile_values]
        find_functions = [ST.find_pv_arrows, ST.find_quad_mis, ST.find_cardinal_mis, ST.find_x_wings, ST.find_y_wings, ST.find_swordfish]

        while not self.game_over:
            board_changed = False
            # Running the functions that place numbers
            for check_function in check_functions:
                if check_function(self.board) is True:
                    board_changed = True

            pv_removed = False
            # Running the functions that only remove numbers
            if board_changed is False:
                for find_function in find_functions:
                    if find_function(self.board) is True:
                        pv_removed = True

            tne_change = False
            # If the other two fail, run the trial and error function
            if board_changed is False and pv_removed is False:
                tne_change = ST.trial_and_error(self, Tile)

            # If all 3 fail, then the board is not solvable or a new solve method is needed
            if board_changed is False and pv_removed is False and tne_change is False:
                break

            self.game_over, _ = ST.isGameOver(self.board)

        unfilter_pvs()

    def input_numbers(self):
        for row in range(9):
            for col in range(9):
                ST.enter_value(self.board, (row, col), self.board[row][col].value, base_numbers=True)


    def clear_board(self):
        """
        This function clears the board so the user can enter new values
        """

        for row in range(9):
            for col in range(9):
                current_tile = self.board[row][col]

                current_tile.value = 0
                current_tile.possible_values = [1, 2, 3, 4, 5, 6, 7, 8, 9]
                current_tile.starting_value = False

                current_tile.button.config(text="", bg="white")
                for number_idx in range(9):
                    current_tile.pv_labels[number_idx].rename(number_idx + 1)
                    current_tile.pv_labels[number_idx].recolor("white")


def click_grid_button(button_location):
    """
    This function represents clicking one of the 81 cells in the puzzle grid.
    """

    # Updating the UI
    for row in game.board:
        for tile in row:
            if tile.starting_value is True:
                tile.button.config(bg="light gray", fg="black")
            else:
                tile.button.config(bg="white", fg="black")
                
    # Update the UI of the clicked button
    b_row, b_col = button_location[0], button_location[1]
    game.board[b_row][b_col].button.config(bg="green", fg="white")
    
    game.selected_button = button_location[0], button_location[1]


def click_number_button(event=None, number_pressed=0):
    """
    This function represents having clicked a number button (either the button in the UI or a keyboard button)
    """

    if number_pressed != 0:
        number_using = number_pressed
    else:
        try:
            number_using = int(event.char)
        except ValueError:
            return None

    if game.showing_values is True and game.selected_button is not None:  # If the game is currently showing the board, and a button has been selected.
        row, col = game.selected_button[0], game.selected_button[1]
        selected_tile = game.board[row][col]

        selected_tile.value = number_using
        selected_tile.button.config(bg="gray", text=number_using, fg="black")
        selected_tile.starting_value = True
    elif game.showing_values is False:  # If the game is currently showing the PVs
        if number_using not in game.filtered_numbers:  # If the number pressed is not currently being filtered in, then filter it in
            game.filtered_numbers.append(number_using)
        else:  # If the number pressed is already being filtered in, then filter it our
            game.filtered_numbers.remove(number_using)

        # Iterating over each cell
        for row in range(9):
            for col in range(9):
                tile = game.board[row][col]

                # Iterating over each PV in the cell
                for number_idx in range(9):
                    if number_idx + 1 not in tile.possible_values or number_idx + 1 not in game.filtered_numbers:  # If the cell is empty OR is being filtered out
                        tile.pv_labels[number_idx].void_label()
                    elif number_idx + 1 in tile.possible_values and number_idx + 1 in game.filtered_numbers:  # If the cell is not empty AND is not being filtered out
                        tile.pv_labels[number_idx].rename(number_idx + 1)
                        tile.pv_labels[number_idx].recolor("white")


def switch_board_view():
    """
    This function switches the view between the value view and the possible value view
    """

    # If currently showing the actual values, then show the possible values
    if game.showing_values:
        unfilter_pvs()

        pv_board_frame.lift(board_frame)

        func_view_switch_button.config(text="Show Board")
        player_view_switch_button.config(text="Show Board")

        unfilter_button.place(relx=0.025, rely=0.8, relwidth=0.95, relheight=0.15)


        game.showing_values = False

    # If showing the possible values, show the actual values
    else:
        board_frame.lift(pv_board_frame)

        func_view_switch_button.config(text="Show Possible Values")
        player_view_switch_button.config(text="Show Possible Values")

        unfilter_button.place_forget()

        game.showing_values = True


def switch_button_view():
    """
    This function switches the buttons available between the regular buttons and the function buttons
    """

    # If showing the player buttons, show the function buttons
    if game.showing_buttons:
        function_buttons_frame.lift(player_buttons_frame)
        button_switch_button.config(text="Show Player Buttons")
        game.showing_buttons = False

    # If showing the function buttons, show the player buttons
    else:
        player_buttons_frame.lift(function_buttons_frame)
        button_switch_button.config(text="Show Functions")
        game.showing_buttons = True


def unfilter_pvs():
    """
    This function removes the filter on the possible values (and as of now is updating the colors)
    """

    game.filtered_numbers.clear()

    # Resetting the labels that still have PVs
    for row in range(9):
        for col in range(9):
            current_cell = game.board[row][col]

            if current_cell.value == 0:
                for number_idx in range(9):  # Iterate over each PV in the cell
                    if number_idx + 1 in current_cell.possible_values:  # If the number is a possible value, then the number and make the bg white
                        current_cell.pv_labels[number_idx].recolor("white")
                        current_cell.pv_labels[number_idx].rename(number_idx + 1)
                    else:
                        current_cell.pv_labels[number_idx].void_label()
            else:
                for number_idx in range(9):
                    if show_marker:
                        if marker_position == "center" and number_idx == 4:
                            current_cell.pv_labels[number_idx].take_parent_value()
                        elif marker_position == "in pv position" and number_idx + 1 == current_cell.value:
                            current_cell.pv_labels[number_idx].take_parent_value()
                        else:
                            current_cell.pv_labels[number_idx].void_label()

                    else:
                        current_cell.pv_labels[number_idx].void_label()

if __name__ == "__main__":
    root = tkinter.Tk()
    root.state("zoomed")

    root.bind("<Key>", click_number_button)

    show_marker = True
    marker_position = "center"  # "in pv position" is the only other supported option for now

    # This frame will hold the tiles of pv values
    pv_board_frame = tkinter.Frame(root, highlightbackground="gray", highlightthickness=4)
    pv_board_frame.place(relx=0.4, rely=0.1, relwidth=0.55, relheight=0.8)
    
    # This frame will hold the tiles of values
    board_frame = tkinter.Frame(root, highlightbackground="gray", highlightthickness=4)
    board_frame.place(relx=0.4, rely=0.1, relwidth=0.55, relheight=0.8)
    
    font = ("Comfortaa (Body)", 24)
    tile_font = ("Comfortaa (Body)", 24, "bold")
    
    game = Game()
    
    # This frame will hold the function buttons
    function_buttons_frame = tkinter.Frame(root, highlightbackground="gray", highlightthickness=1, bg="gray")
    function_buttons_frame.place(relx=0.05, rely=0.1, relwidth=0.2, relheight=0.8)
    
    # This frame will hold the player's buttons
    player_buttons_frame = tkinter.Frame(root, highlightbackground="gray", highlightthickness=1, bg="gray")
    player_buttons_frame.place(relx=0.05, rely=0.1, relwidth=0.2, relheight=0.8)
    
    # Iterating over each quadrant
    for i_quad_row in range(3):
        for i_quad_col in range(3):
            tile_number = i_quad_row * 3 + i_quad_col + 1
            
            # Creating the number buttons
            num_frame = tkinter.Frame(player_buttons_frame, highlightbackground="gray", highlightthickness=1)
            num_frame.place(relx=i_quad_col / 3, rely=i_quad_row / 9, relwidth=1 / 3, relheight=1 / 9)
            num_button = tkinter.Button(num_frame, relief="solid", text=tile_number, command=lambda button_number=tile_number: click_number_button(number_pressed=button_number), font=font, bd=0)
            num_button.place(relx=0, rely=0, relwidth=1, relheight=1)
            
            # Creating the frames for the quadrants of numbers
            quadrant_frame = tkinter.Frame(board_frame, highlightbackground="gray", highlightthickness=2)
            quadrant_frame.place(relx=i_quad_col / 3, rely=i_quad_row / 3, relwidth=1 / 3, relheight=1 / 3)
            
            # Creating the frames for the quadrants of PVs
            middle_frame = tkinter.Frame(pv_board_frame, highlightbackground="gray", highlightthickness=2)
            middle_frame.place(relx=i_quad_col / 3, rely=i_quad_row / 3, relwidth=1 / 3, relheight=1 / 3)
            
            # Iterating over each cell in the quadrant
            for i_cell_row in range(3):
                for i_cell_col in range(3):
                    tile_row = i_quad_row * 3 + i_cell_row + 1
                    tile_col = i_quad_col * 3 + i_cell_col + 1
                    
                    i_tile = game.board[tile_row - 1][tile_col - 1]
                    
                    # Creating the frames and buttons for the grid cells
                    tile_frame = tkinter.Frame(quadrant_frame, highlightbackground="gray", highlightthickness=2)
                    tile_frame.place(relx=i_cell_col / 3, rely=i_cell_row / 3, relwidth=1 / 3, relheight=1 / 3)
                    i_tile.button = tkinter.Button(tile_frame, relief="solid", command=lambda button_position=(tile_row - 1, tile_col - 1): click_grid_button(button_position), font=tile_font, bd=0, bg="white")
                    i_tile.button.place(relx=0, rely=0, relwidth=1, relheight=1)
                    
                    # Creating the PV frames for the grid cells
                    inner_frame = tkinter.Frame(middle_frame, highlightbackground="gray", highlightthickness=1)
                    inner_frame.place(relx=i_cell_col / 3, rely=i_cell_row / 3, relwidth=1 / 3, relheight=1 / 3)
                    
                    # Iterating over each PV for the cell
                    for pv_row in range(3):
                        for pv_col in range(3):
                            number = pv_row * 3 + pv_col + 1
                            
                            # Creating the PV label
                            label_x = pv_col / 3
                            label_y = pv_row / 3
                            rel_width = 1 / 3
                            rel_height = 1 / 3

                            i_tile.pv_labels.append(TKT.Label(inner_frame, i_tile, label_x, label_y, rel_width, rel_height, text=number))

    # ST.load_board(game)

    function_frames = []
    for frame_idx in range(13):
        function_frame = tkinter.Frame(function_buttons_frame, highlightbackground="gray", highlightthickness=4)
        function_frame.place(relx=0, rely=frame_idx / 13, relwidth=1, relheight=1 / 13)
        function_frames.append(function_frame)
    
    # Creating the button that solves the game
    solve_button = tkinter.Button(player_buttons_frame, text="Solve Board", command=partial(game.regular_solve), font=font, bd=0)  # Change "tne_solve" to "regular_solve" to use the other solve method
    solve_button.place(relx=0.025, rely=0.4, relwidth=0.95, relheight=0.15)

    # Creating the button that switches the view between the actual values and possible values
    player_view_switch_button = tkinter.Button(player_buttons_frame, text="Show Possible Values", command=lambda: switch_board_view(), font=font, bd=0)
    player_view_switch_button.place(relx=0.025, rely=0.6, relwidth=0.95, relheight=0.15)

    # Creating the button that clears the board
    clear_board_button = tkinter.Button(player_buttons_frame, text="Clear Board", command=partial(game.clear_board), font=font, bd=0)
    clear_board_button.place(relx=0.025, rely=0.8, relwidth=0.95, relheight=0.15)

    # Creating the button that unfilters the possible values (not placing so it's hidden on the main board until later).
    unfilter_button = tkinter.Button(player_buttons_frame, text="Unfilter Possible Values\n(and load new colors)", command=unfilter_pvs, font=font, bd=0)

    # Creating the button that switches between the player buttons and function buttons
    button_switch_button = tkinter.Button(root, text="Show Functions", command=lambda: switch_button_view(), bd=0)
    button_switch_button.place(relx=0, rely=0, relwidth=0.1, relheight=0.05)



    # Creating the button that runs the quadrant function
    quadrant_button = tkinter.Button(function_frames[0], text="Check Quadrants", command=lambda: ST.check_quadrant_values(game.board), font=font, bd=0)
    quadrant_button.place(relwidth=1, relheight=1)
    
    # Creating the button that runs the cardinal function
    cardinal_button = tkinter.Button(function_frames[1], text="Check Cardinals", command=lambda: ST.check_cardinal_values(game.board), font=font, bd=0)
    cardinal_button.place(relwidth=1, relheight=1)
    
    # Creating the button that runs the check tiles function
    tiles_button = tkinter.Button(function_frames[2], text="Check Tiles", command=lambda: ST.check_tile_values(game.board), font=font, bd=0)
    tiles_button.place(relwidth=1, relheight=1)



    # Creating the button that runs the PV arrows function
    pv_arrows_button = tkinter.Button(function_frames[3], text="Find Arrows", command=lambda: ST.find_pv_arrows(game.board), font=font, bd=0)
    pv_arrows_button.place(relwidth=1, relheight=1)

    # Creating the button that runs the quadrant MI function
    quad_mi_button = tkinter.Button(function_frames[4], text="Find Quadrant MIs", command=lambda: ST.find_quad_mis(game.board), font=font, bd=0)
    quad_mi_button.place(relwidth=1, relheight=1)

    # Creating the button that runs the cardinal MI function
    cardinal_mi_button = tkinter.Button(function_frames[5], text="Find Cardinal MIs", command=lambda: ST.find_cardinal_mis(game.board), font=font, bd=0)
    cardinal_mi_button.place(relwidth=1, relheight=1)

    # Creating the button that runs the x-wing button
    x_wing_button = tkinter.Button(function_frames[6], text="Find X-Wings", command=lambda: ST.find_x_wings(game.board), font=font, bd=0)
    x_wing_button.place(relwidth=1, relheight=1)

    # Creating the button that runs the y-wing button
    y_wing_button = tkinter.Button(function_frames[7], text="Find Y-Wings", command=lambda: ST.find_y_wings(game.board), font=font, bd=0)
    y_wing_button.place(relwidth=1, relheight=1)

    # Creating the button that runs the swordfish function
    swordfish_button = tkinter.Button(function_frames[8], text="Find Swordfish", command=lambda: ST.find_swordfish(game.board), font=font, bd=0)
    swordfish_button.place(relwidth=1, relheight=1)

    # Creating the button that solves by trial and error
    tne_button = tkinter.Button(function_frames[9], text="Trial and Error", command=lambda: ST.trial_and_error(game, Tile), font=font, bd=0)
    tne_button.place(relwidth=1, relheight=1)

    input_button = tkinter.Button(function_frames[10], text="Input Numbers", command=partial(game.input_numbers), font=font, bd=0)
    input_button.place(relwidth=1, relheight=1)


    # Creating the button that switches between the value view and the possible value view
    func_view_switch_button = tkinter.Button(function_frames[12], text="Show Possible Values", relief="solid", command=lambda: switch_board_view(), font=font, bd=0)
    func_view_switch_button.place(relwidth=1, relheight=1)


    root.mainloop()
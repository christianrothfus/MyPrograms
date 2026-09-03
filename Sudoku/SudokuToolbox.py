def isGameOver(game_board):
    """
    This function checks if the game is over.
    If each tile has a non-zero value, then the game ends.

    The return statement is formatted as
        return (game over), (valid board)
    """

    for row in game_board:
        for tile in row:

            # If there is a tile with value of zero, then the board has not been solved.
            if tile.value == 0:
                return False, None

    # Checking if each row and column is valid
    for primary_cardinal in range(9):
        row_values, col_values = [], []
        for secondary_cardinal in range(9):
            row_values.append(game_board[primary_cardinal][secondary_cardinal].value)
            col_values.append(game_board[secondary_cardinal][primary_cardinal].value)

        if list(set(row_values)) != [1, 2, 3, 4, 5, 6, 7, 8, 9]:  # If there's not exactly one of each number in the row
            return True, False
        if list(set(col_values)) != [1, 2, 3, 4, 5, 6, 7, 8, 9]:  # If there's not exactly one of each number in the column
            return True, False

    # Checking if each quadrant is valid
    for quad_row in range(3):
        for quad_col in range(3):
            quadrant_numbers = []

            for cell_row in range(3):
                for cell_col in range(3):
                    row = (quad_row * 3) + cell_row
                    col = (quad_col * 3) + cell_col

                    quadrant_numbers.append(game_board[row][col].value)

            if list(set(quadrant_numbers)) != [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                return True, False

    return True, True

def check_cardinal_values(game_board):
    """
    This function iterates over each row and column to see if any numbers can only be placed in one location.
    """

    board_change_made = False
    for primary_cardinal in range(9):  # Iterating over each row/column
        for number_checking in range(1, 10):  # Iterating over each number
            col_indexes, row_indexes = [], []

            for secondary_cardinal in range(9):  # Iterating over each cell in the row/column
                if number_checking in game_board[primary_cardinal][secondary_cardinal].possible_values:  # If the number is in the current cell of the row
                    col_indexes.append(secondary_cardinal)
                if number_checking in game_board[secondary_cardinal][primary_cardinal].possible_values:  # If the number is in the current cell of the column
                    row_indexes.append(secondary_cardinal)

            if len(col_indexes) == 1:  # If the current number can only be placed in one spot on the row
                enter_value(game_board, (primary_cardinal, col_indexes[0]), number_checking)
                board_change_made = True

            if len(row_indexes) == 1:  # If the current number can only be placed in one spot on the column
                enter_value(game_board, (row_indexes[0], primary_cardinal), number_checking)
                board_change_made = True

    return board_change_made


def check_quadrant_values(game_board):
    """
    This function iterates over each quadrant to see if any numbers can only be placed in one location.
    """

    board_change_made = False

    # Iterating over each quadrant
    for quad_row_idx in range(3):
        for quad_col_idx in range(3):

            for number in range(1, 10):  # Iterating over each number
                number_indexes = []

                # Iterating over each cell in quadrant
                for cell_row_idx in range(3):
                    for cell_col_idx in range(3):
                        row_idx = quad_row_idx * 3 + cell_row_idx
                        col_idx = quad_col_idx * 3 + cell_col_idx

                        if number in game_board[row_idx][col_idx].possible_values:  # If the current number can be placed in the current cell
                            number_indexes.append((row_idx, col_idx))  # Store the cell position

                if len(number_indexes) == 1:  # If there is only one possible place in the quadrant for the value
                    enter_value(game_board, (number_indexes[0][0], number_indexes[0][1]), number)
                    board_change_made = True

    return board_change_made


def check_tile_values(game_board):
    """
    This function iterates over each tile to see if any tiles have only possible value.
    """

    board_change_made = False

    # Iterating over each cell
    for row_idx in range(9):
        for col_idx in range(9):

            if len(game_board[row_idx][col_idx].possible_values) == 1:  # If the cell only has one possible number, then enter the number
                enter_value(game_board, (row_idx, col_idx), game_board[row_idx][col_idx].possible_values[0])
                board_change_made = True

    return board_change_made


def find_pv_arrows(game_board):
    """
    This function iterates over each quadrant to see if any numbers are exclusive to a row or column in the quadrant and updates PVs accordingly.
    """

    board_change_made = False

    # Iterating over each quadrant
    for quad_row_idx in range(3):
        for quad_col_idx in range(3):

            for number in range(1, 10):  # Iterating over each number
                number_row_locations = []
                number_col_locations = []

                # Iterating over each cell in the quadrant
                for cell_row in range(3):
                    for cell_col in range(3):
                        row_idx = quad_row_idx * 3 + cell_row
                        col_idx = quad_col_idx * 3 + cell_col

                        if number in game_board[row_idx][col_idx].possible_values:
                            number_row_locations.append(row_idx)
                            number_col_locations.append(col_idx)

                unique_row_locations, unique_col_locations = list(set(number_row_locations)), list(set(number_col_locations))

                if len(unique_row_locations) == 1:  # If all the possible values are on the same row
                    for i_position in range(9):
                        if i_position not in unique_col_locations:
                            if remove_pv(game_board, (unique_row_locations[0], i_position), number) is True:
                                board_change_made = True
                if len(unique_col_locations) == 1:  # If all the possible values are on the same column
                    for i_position in range(9):
                        if i_position not in unique_row_locations:
                            if remove_pv(game_board, (i_position, unique_col_locations[0]), number) is True:
                                board_change_made = True

    return board_change_made


def find_cardinal_mis(game_board):
    """
    This function finds sets of PVs that mutually exclusive within rows or columns and updates PVs accordingly.
    """

    board_change_made = False
    for primary_cardinal in range(9):  # Iterating over each row/column
        for set_size in range(2, 6):  # Iterating over each desired set size
            number_set = [x for x in range(1, set_size + 1)]  # This represents the current numbers checking

            while number_set[0] <= 9 - set_size + 1:

                # The number of relevant cells found along rows or columns respectively
                row_cells_found = 0
                col_cells_found = 0

                # The locations the relevant cells were found
                row_number_locations = []
                col_number_locations = []

                # The number of times each number was found along the row or column respectively
                row_number_counts = [0 for _ in range(set_size)]
                col_number_counts = [0 for _ in range(set_size)]

                for secondary_cardinal in range(9):  # Iterating over each cell in the row/column
                    row_idx1 = primary_cardinal
                    col_idx1 = secondary_cardinal

                    row_idx2 = secondary_cardinal
                    col_idx2 = primary_cardinal

                    row_number_found = False
                    col_number_found = False
                    for number in number_set:  # Iterating over each number in the set
                        if number in game_board[row_idx1][col_idx1].possible_values:  # If the number can be placed in the current cell along the row
                            row_number_counts[number_set.index(number)] += 1
                            row_number_locations.append((row_idx1, col_idx1))
                            row_number_found = True
                        if number in game_board[row_idx2][col_idx2].possible_values:  # If the number can be placed in the current cell along the column
                            col_number_counts[number_set.index(number)] += 1
                            col_number_locations.append((row_idx2, col_idx2))
                            col_number_found = True

                    if row_number_found is True:
                        row_cells_found += 1
                    if col_number_found is True:
                        col_cells_found += 1

                if row_cells_found == set_size:  # If the correct number of cells were found along the row
                    if min(row_number_counts) > 1:  # If each number in the set was found at least twice

                        # Remove the PVs of numbers not in the set from the set location
                        for location_tuple in row_number_locations:
                            row, col = location_tuple[0], location_tuple[1]

                            for number in range(1, 10):
                                if number not in number_set:
                                    if remove_pv(game_board, (row, col), number) is True:
                                        board_change_made = True

                if col_cells_found == set_size:  # If the correct number cells were found along the column
                    if min(col_number_counts) > 1:  # If each number in the set was found at least twice

                        # Remove the PVs of numbers not in the set from the set location
                        for location_tuple in col_number_locations:
                            row, col = location_tuple[0], location_tuple[1]

                            for number in range(1, 10):
                                if number not in number_set:
                                    if remove_pv(game_board, (row, col), number) is True:
                                        board_change_made = True

                # Incrementing the number set
                number_set[-1] += 1
                for number_idx in range(set_size - 1, -1, -1):
                    if number_set[number_idx] > 9 - set_size + number_idx + 1:
                        if number_idx != 0:
                            number_set[number_idx - 1] += 1
                            number_set[number_idx] = 0

                for number_idx in range(1, set_size):
                    if number_set[number_idx] == 0:
                        number_set[number_idx] = number_set[number_idx - 1]  # TODO Check if there should be a +1 here (no balls)

    return board_change_made


def find_quad_mis(game_board):
    """
    This function finds sets of PVs that are mutually inclusive within quadrants and updates PVs accordingly.
    """

    board_change_made = False

    # Iterating over each quadrant
    for quad_row_idx in range(3):
        for quad_col_idx in range(3):

            for set_size in range(2, 6):  # Iterating over each desired set size
                number_set = [x for x in range(1, set_size + 1)]

                while number_set[0] <= 9 - set_size + 1:
                    cells_found = 0  # The number of relevant cells within the quadrant
                    number_locations = []  # The locations of the relevant cells
                    number_counts = [0 for _ in range(set_size)]  # The number of times each of the numbers in the set were found

                    # Iterating over each cell in the quadrant
                    for cell_row_idx in range(3):
                        for cell_col_idx in range(3):

                            row_idx = quad_row_idx * 3 + cell_row_idx
                            col_idx = quad_col_idx * 3 + cell_col_idx

                            number_found = False
                            for number in number_set:  # Iterating over each number in the set
                                if number in game_board[row_idx][col_idx].possible_values:  # If the number is a PV of the current cell
                                    number_counts[number_set.index(number)] += 1
                                    number_locations.append((row_idx, col_idx))
                                    number_found = True

                            if number_found is True:
                                cells_found += 1

                    if cells_found == set_size:  # If the number of relevant cells is the same as the set size
                        if min(number_counts) > 1:  # If each number of the set was found at least twice

                            # Remove the PVs of each number not in the set from the relevant cells
                            for location_tuple in number_locations:
                                row, col = location_tuple[0], location_tuple[1]

                                for number in range(1, 10):
                                    if number not in number_set:
                                        if remove_pv(game_board, (row, col), number) is True:
                                            board_change_made = True

                    # Increment the number set
                    number_set[-1] += 1
                    for number_idx in range(set_size - 1, -1, -1):
                        if number_set[number_idx] > 9 - set_size + number_idx + 1:
                            if number_idx != 0:
                                number_set[number_idx - 1] += 1
                                number_set[number_idx] = 0

                    for number_idx in range(1, set_size):
                        if number_set[number_idx] == 0:
                            number_set[number_idx] = number_set[number_idx - 1]  # TODO Check if there should be a +1 here (no balls)

    return board_change_made


def find_x_wings(game_board):
    """
    This function looks across rows to find possible values that create a box or x-wing shape and updates PVs accordingly
    https://sudoku.com/sudoku-rules/h-wing/
    """

    board_change_made = False
    for number in range(1, 10):
        relevant_rows, relevant_cols = [], []
        for primary_cardinal in range(9):
            current_row_positions, current_col_positions = [], []

            for secondary_cardinal in range(9):
                if number in game_board[primary_cardinal][secondary_cardinal].possible_values:
                    current_row_positions.append((primary_cardinal, secondary_cardinal))
                if number in game_board[secondary_cardinal][primary_cardinal].possible_values:
                    current_col_positions.append((secondary_cardinal, primary_cardinal))

            if len(current_row_positions) == 2:
                relevant_rows.append(current_row_positions)
            if len(current_col_positions) == 2:
                relevant_cols.append(current_col_positions)

        if len(relevant_rows) >= 2:

            # Iterating over each combination of rows
            for idx1 in range(0, len(relevant_rows) - 1):
                for idx2 in range(idx1 + 1, len(relevant_rows)):

                    # Taking the columns of each cell
                    #                        [row][cell][row/column]
                    row1_col1 = relevant_rows[idx1][0][1]
                    row1_col2 = relevant_rows[idx1][1][1]

                    row2_col1 = relevant_rows[idx2][0][1]
                    row2_col2 = relevant_rows[idx2][1][1]

                    if (row1_col1 == row2_col1 and row1_col2 == row2_col2) or (row1_col1 == row2_col2 and row1_col2 == row2_col1):  # TODO This second and statement is probably redundant
                        row1, row2 = relevant_rows[idx1][0][0], relevant_rows[idx2][0][0]
                        col1, col2 = row1_col1, row1_col2
                        for iter_position in range(9):
                            if iter_position != row1 and iter_position != row2:
                                if remove_pv(game_board, (iter_position, col1), number) or remove_pv(game_board, (iter_position, col2), number) is True:
                                    board_change_made = True
                            if iter_position != col1 and iter_position != col2:
                                if remove_pv(game_board, (row1, iter_position), number) or remove_pv(game_board, (row2, iter_position), number) is True:
                                    board_change_made = True

        if len(relevant_cols) >= 2:

            # Iterating over each combination of rows
            for idx1 in range(0, len(relevant_cols) - 1):
                for idx2 in range(idx1 + 1, len(relevant_cols)):

                    # Taking the row of each cell
                    #                        [col][cell][row/column]
                    col1_row1 = relevant_cols[idx1][0][0]
                    col1_row2 = relevant_cols[idx1][1][0]

                    col2_row1 = relevant_cols[idx2][0][0]
                    col2_row2 = relevant_cols[idx2][1][0]

                    if (col1_row1 == col2_row1 and col1_row2 == col2_row2) or (col1_row1 == col2_row2 and col1_row2 == col2_row1):  # TODO This second and statement is probably redundant
                        col1, col2 = relevant_cols[idx1][0][1], relevant_cols[idx2][0][1]
                        row1, row2 = col1_row1, col1_row2
                        for iter_position in range(9):
                            if iter_position != col1 and iter_position != col2:
                                if remove_pv(game_board, (row1, iter_position), number) or remove_pv(game_board, (row2, iter_position), number) is True:
                                    board_change_made = True
                            if iter_position != row1 and iter_position != row2:
                                if remove_pv(game_board, (iter_position, col1), number) or remove_pv(game_board, (iter_position, col2), number) is True:
                                    board_change_made = True

    return board_change_made


def find_y_wings(game_board):
    """
    This function looks for y-wing patterns. I don't want to yap, here is the explanation.
    https://sudoku.com/sudoku-rules/y-wing/
    """

    board_change_made = False

    # Iterating over each cell
    for row in range(9):
        for col in range(9):
            row_matches, col_matches = [], []
            current_tile = game_board[row][col]

            if len(current_tile.possible_values) == 2:  # If the current cell has two possible values

                # Getting the cells in the same row/column that also have exactly two values
                for iter_position in range(9):
                    if len(game_board[row][iter_position].possible_values) == 2:
                        row_matches.append((row, iter_position))
                    if len(game_board[iter_position][col].possible_values) == 2:
                        col_matches.append((iter_position, col))

                if len(row_matches) > 0 and len(col_matches) > 0:  # If there is at least one possible cell in both the row and column
                    pivot_num1, pivot_num2 = current_tile.possible_values[0], current_tile.possible_values[1]

                    # Checking all combinations of numbers
                    for row_item in row_matches:
                        for col_item in col_matches:
                            row_num1, row_num2 = game_board[row_item[0]][row_item[1]].possible_values[0], game_board[row_item[0]][row_item[1]].possible_values[1]
                            col_num1, col_num2 = game_board[col_item[0]][col_item[1]].possible_values[0], game_board[col_item[0]][col_item[1]].possible_values[1]

                            all_nums = [pivot_num1, pivot_num2, row_num1, row_num2, col_num1, col_num2]  # Creating a list of all the numbers
                            all_unique_nums = list(set(all_nums))  # Getting the unique numbers

                            if len(all_unique_nums) == 3:  # If there are 3 unique numbers among the six numbers
                                if len({(pivot_num1, pivot_num2), (row_num1, row_num2), (col_num1, col_num2)}) == 3:  # If each set of numbers are unique
                                    all_unique_nums.remove(pivot_num1)
                                    all_unique_nums.remove(pivot_num2)
                                    number_removing = all_unique_nums[0]

                                    if remove_pv(game_board, (col_item[0], row_item[1]), number_removing) is True:
                                        board_change_made = True

    return board_change_made


def find_swordfish(game_board):
    """
    This function looks for swordfish patterns. I don't want to yap, here is the explanation.
    https://sudoku.com/sudoku-rules/swordfish/
    """

    board_change_made = False
    for number in range(1, 10):  # Iterating through each number
        relevant_rows, relevant_cols = [], []
        for primary_cardinal in range(9):  # Iterating through each row/column
            current_row_positions, current_col_positions = [], []

            for secondary_cardinal in range(9):  # Iterating through each cell in the row/column

                # Getting the possible values
                if number in game_board[primary_cardinal][secondary_cardinal].possible_values:
                    current_row_positions.append((primary_cardinal, secondary_cardinal))
                if number in game_board[secondary_cardinal][primary_cardinal].possible_values:
                    current_col_positions.append((secondary_cardinal, primary_cardinal))

            # If there are two locations for the number in the row/column, save the list of positions for later
            if len(current_row_positions) == 2:
                relevant_rows.append(current_row_positions)
            if len(current_col_positions) == 2:
                relevant_cols.append(current_col_positions)

        if len(relevant_rows) >= 3:

            # Iterating through each combination of saved rows
            for idx1 in range(0, len(relevant_rows) - 2):
                for idx2 in range(idx1 + 1, len(relevant_rows) - 1):
                    for idx3 in range(idx2 + 1, len(relevant_rows)):

                        # Taking the column of each cell
                        #                        [row][cell][row/column]
                        row1_col1 = relevant_rows[idx1][0][1]
                        row1_col2 = relevant_rows[idx1][1][1]

                        row2_col1 = relevant_rows[idx2][0][1]
                        row2_col2 = relevant_rows[idx2][1][1]

                        row3_col1 = relevant_rows[idx3][0][1]
                        row3_col2 = relevant_rows[idx3][1][1]

                        all_col_nums = [row1_col1, row1_col2, row2_col1, row2_col2, row3_col1, row3_col2]  # Creating a list of all the column locations
                        unique_col_nums = list(set(all_col_nums))  # Getting the unique column locations

                        if len(unique_col_nums) == 3:  # If there are 3 unique columns among the cells
                            if len({(row1_col1, row1_col2), (row2_col1, row2_col2), (row3_col1, row3_col2)}) == 3:  # If each set of columns are unique
                                row1, row2, row3 = relevant_rows[idx1][0][0], relevant_rows[idx2][0][0], relevant_rows[idx3][0][0]
                                col1, col2, col3 = unique_col_nums[0], unique_col_nums[1], unique_col_nums[2]

                                # Removing the number as a PV from each cell in the rows that aren't on the same column
                                for i_row in range(9):
                                    if i_row != row1 and i_row != row2 and i_row != row3:
                                        if remove_pv(game_board, (i_row, col1), number) or remove_pv(game_board, (i_row, col2), number) or remove_pv(game_board, (i_row, col3), number):
                                            board_change_made = True

        if len(relevant_cols) >= 3:

            # Iterating through each set of saved columns
            for idx1 in range(0, len(relevant_cols) - 2):
                for idx2 in range(idx1 + 1, len(relevant_cols) - 1):
                    for idx3 in range(idx2 + 1, len(relevant_cols)):

                        # Taking the row of each cell
                        #                        [row][cell][row/column]
                        col1_row1 = relevant_cols[idx1][0][0]
                        col1_row2 = relevant_cols[idx1][1][0]

                        col2_row1 = relevant_cols[idx2][0][0]
                        col2_row2 = relevant_cols[idx2][1][0]

                        col3_row1 = relevant_cols[idx3][0][0]
                        col3_row2 = relevant_cols[idx3][1][0]

                        all_row_nums = [col1_row1, col1_row2, col2_row1, col2_row2, col3_row1, col3_row2]  # Creating a list of all the row locations
                        unique_row_nums = list(set(all_row_nums))  # Getting the unique row locations

                        if len(unique_row_nums) == 3:  # If there are 3 unique rows among the cells
                            if len({(col1_row1, col1_row2), (col2_row1, col2_row2), (col3_row1, col3_row2)}) == 3:  # If each set of rows are unique
                                col1, col2, col3 = relevant_cols[idx1][0][1], relevant_cols[idx2][0][1], relevant_cols[idx3][0][1]
                                row1, row2, row3 = unique_row_nums[0], unique_row_nums[1], unique_row_nums[2]

                                # Removing the number as a PV from each cell in the rows that aren't on the same column
                                for i_col in range(9):
                                    if i_col != col1 and i_col != col2 and i_col != col3:
                                        if remove_pv(game_board, (row1, i_col), number) or remove_pv(game_board, (row2, i_col), number) or remove_pv(game_board, (row3, i_col), number):
                                            board_change_made = True

    return board_change_made

def enter_value(game_board, tile_location, number_entering, base_numbers=False):
    """
    This function represents the placing of a number in a cell.
    """
    row, col = tile_location[0], tile_location[1]
    current_tile = game_board[row][col]

    if number_entering == 0:  # If the current tile is not empty
        return
    
    current_tile.value = number_entering
    
    update_possible_tile_values(game_board, tile_location)

    if current_tile.copy is True:
        return
    
    current_tile.button.config(text=number_entering)

    if base_numbers is True:
        current_tile.button.config(bg="light gray")


def load_board(game):
    with open("SudokuBoard.txt") as file:
        reading_lines = file.readlines()
        passing_lines = []

        for line in reading_lines:
            line_list = line.split(", ")
            temp_list = []

            for line_idx in range(len(line_list)):
                temp_list.append(int(line_list[line_idx].strip()))

            passing_lines.append(temp_list)

    # Updating the tile classes
    for row_idx in range(9):
        for col_idx in range(9):
            tile_value = passing_lines[row_idx][col_idx]
            game.board[row_idx][col_idx].value = tile_value
            if tile_value != 0:
                game.board[row_idx][col_idx].button.config(text=passing_lines[row_idx][col_idx])
                game.board[row_idx][col_idx].starting_value = True

            enter_value(game.board,(row_idx, col_idx), game.board[row_idx][col_idx].value, base_numbers=True)


def remove_pv(game_board, location, number_removing):
    """
    This function represents the removing of a value as a possible number from a cell. It updates both the board variables and the UI.
    """

    row, col = location[0], location[1]
    current_tile = game_board[row][col]

    if number_removing in current_tile.possible_values:
        current_tile.possible_values.remove(number_removing)

        if current_tile.copy is False:
            current_tile.pv_labels[number_removing - 1].void_label()

        return True


def trial_and_error(game, tile_class):
    """
    This function removes possible values by finding inputs that results in invalid board states.
    """

    board_copy = [[tile_class() for _ in range(9)] for _ in range(9)]

    # Iterating through each cell
    for row in range(9):
        for col in range(9):

            current_pvs = game.board[row][col].possible_values

            for number in current_pvs:

                # Creating a copy of the board
                for i_row in range(9):
                    for i_col in range(9):
                        board_copy[i_row][i_col].take_values(game.board[i_row][i_col])

                invalid_board = False
                enter_value(board_copy, (row, col), number)

                # Running a few solve functions
                for _ in range(3):
                    check_quadrant_values(board_copy)
                    check_cardinal_values(board_copy)
                    check_tile_values(board_copy)

                # See if the new board state can be solved
                for row_element in board_copy:
                    for tile in row_element:
                        if tile.value == 0 and len(tile.possible_values) == 0:
                            invalid_board = True

                if invalid_board is True:
                    remove_pv(game.board, (row, col), number)
                    # pv_validities[number - 1] = (False, number)

            # Below is an outdated version of the trial and error solver. Notably, it would place a value if it found one.

            # if len(current_pvs) == 2:  # If the cell has only two possible values (arbitrary/for simplicity)
            #     for number_idx in range(2):  # Iterating through both of the possible numbers
            #
            #         # Copying the game board
            #         for i_row in range(9):
            #             for i_col in range(9):
            #                 board_copy[i_row][i_col].take_values(game.board[i_row][i_col])
            #
            #         active_number = current_pvs[number_idx]  # The number we are testing
            #         inactive_number = current_pvs[abs(number_idx - 1)]  # The number we are not testing
            #
            #         invalid_board = False
            #         enter_value(board_copy, (row, col), active_number)  # Input the number
            #
            #         # Run a few solving functions
            #         for _ in range(3):
            #             check_quadrant_values(board_copy)
            #             check_cardinal_values(board_copy)
            #             check_tile_values(board_copy)
            #
            #         # See if the new board state can be solved
            #         for row_element in board_copy:
            #             for tile in row_element:
            #                 if tile.value == 0 and len(tile.possible_values) == 0:
            #                     invalid_board = True
            #
            #         if invalid_board is True:  # If the new board state cannot be solved, then we know the other number must be valid
            #             enter_value(game.board,(row, col), inactive_number)
            #             return True



def update_possible_tile_values(game_board, tile_location):
    """
    This function updates the possible values for a cell, and it's quadrant, row, and column.
    """

    row, col = tile_location[0], tile_location[1]
    current_tile = game_board[row][col]
    t_value = current_tile.value

    pvs_removing = current_tile.possible_values.copy()
    for pv in pvs_removing:
        remove_pv(game_board, (row, col), pv)

    for iter_position in range(9):  # Updating the possible values along the rows and columns
        remove_pv(game_board, (row, iter_position), t_value)
        remove_pv(game_board, (iter_position, col), t_value)

    # Defining which quadrant the cell is in
    cell_row_idx = row // 3 * 3
    cell_col_idx = col // 3 * 3

    # Removing the tile from each cell in the quadrant
    for i_row in range(cell_row_idx, cell_row_idx + 3):
        for i_col in range(cell_col_idx, cell_col_idx + 3):
            remove_pv(game_board, (i_row, i_col), t_value)
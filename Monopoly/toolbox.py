# TODO Build a 'Snapshot' class that holds stuff (what is the point really?)


class GameEvent:
    """
    An object holding a record of an event happening in the game.
    """
    def __init__(self, player, turn_number, game_state_number, message):
        self.player = player
        self.turn_number = turn_number
        self.game_state_number = game_state_number
        self.message = message

    def print_message(self) -> None:
        """
        This function prints the game event's message to the console
        """
        print(self.get_message())

    def get_message(self) -> str:
        """
        This function returns a string summarizing the event
        """
        return f"Turn {self.turn_number} - {self.player} : {self.message}"


class GameRecord:
    """
    An object holding a dictionary of players and an associated stat over time.
    """
    def __init__(self, players: list):
        self.data = {str(player): [] for player in players}

    def record_data(self, player, record):
        self.data[str(player)].append(record)

    def keys(self) -> list:
        """
        Returns the keys in the data dictionary as a list
        """

        return list(self.data.keys())

    def values(self) -> list:
        """
        Returns the values in the data dictionary as a list
        """
        return list(self.data.values())


class GameState:
    """
    An object that holds information regarding a particular game state
    """
    def __init__(self, players: dict, properties: dict):

        # A dictionary of each player and their relevant information
        self.players = players

        # A dictionary of each property and their relevant information
        self.properties = properties.copy()


class ToolDict:
    """
    A custom dictionary class built on top of a dictionary that provides added functionality.
    """
    def __init__(self, base_dict: dict={}):
        self.data = base_dict.copy()

    def get_value(self, key):
        return self.data[key]

    def set_value(self, key, value):
        self.data[key] = value


    def add(self, key, value):
        """
        Adds the key, value pair to the underlying dictionary. Overwrites the value at that key if already present.\n
        Returns None
        """
        self.data[key] = value

    def remove(self, key):
        """
        Removes the key and associated value from the underlying dictionary.\n
        Returns None and raises an error if the key is not found.
        """
        if key not in self.data.keys():
            raise Exception(f"{key} not in keys, cannot remove.")
        
        self.data.pop(key)

    def safe_remove(self, key):
        """
        Removes the key and associated value from the underlying dictionary.\n
        Returns None, but does not raise an error if the key is not found.
        """
        if key in self.data.keys():
            self.data.pop(key)

    def keys(self) -> list:
        """
        Returns the keys of the dictionary as a list
        """
        return list(self.data.keys())

    def values(self) -> list:
        """
        Returns the values of the dictionary as a list
        """
        return list(self.data.values())

    def items(self) -> list:
        """
        Returns the items of the dictionary as a list.
        """
        dict_items = []
        dict_keys, dict_values = self.keys(), self.values()

        for idx in range(len(self.data)):
            dict_items.append((dict_keys[idx], dict_values[idx]))
        return dict_items

    def is_empty(self) -> bool:
        """
        Returns True if the underlying dictionary is empty, False otherwise.
        """
        return self.data == dict()


    def get_value_key(self, value):
        """
        Returns the first key from the underlying dictionary for a given value.
        """
        value_idx = list(self.data.values()).index(value)
        key = list(self.data.keys())[value_idx]
        return key

    def get_min_key(self):
        """
        Returns the smallest key.
        """
        return min(self.data.keys())

    def get_max_key(self):
        """
        Returns the largest key.
        """
        return max(self.data.keys())


    def get_min_value(self):
        """
        Returns the smallest value.
        """
        return min(self.data.values())

    def get_max_value(self):
        """
        Returns the largest value.
        """
        return max(self.data.values())


    def get_min_key_value(self):
        """
        Returns the value associated with the minimum key.
        """
        min_key = self.get_min_key()
        return self.data[min_key]

    def get_max_key_value(self):
        """
        Returns the value associated with the maximum key.
        """
        max_key = self.get_max_key()
        return self.data[max_key]


    def get_min_value_key(self):
        """
        Returns the key associated with the minimum value.
        """
        min_value = self.get_min_value()
        min_value_key = self.get_value_key(min_value)
        return min_value_key

    def get_max_value_key(self):
        """
        Returns the key associated with the maximum value.
        """
        max_value = self.get_max_value()
        max_value_key = self.get_value_key(max_value)
        return max_value_key


    def sort_by_value(self, ascending: bool=True):
        """
        Replaces the underlying dictionary with a dictionary sorted by the value.\n
        Returns None.
        """
        sorted_dict = {}

        while len(self.data.keys()) > 0:
            if ascending is True:
                value_placing = self.get_min_value()
                key_placing = self.get_min_value_key()
            else:
                value_placing = self.get_max_value()
                key_placing = self.get_max_value_key()
            sorted_dict[key_placing] = value_placing

            self.data.pop(key_placing)

        self.data = sorted_dict

    def __str__(self):
        return self.data.__str__()
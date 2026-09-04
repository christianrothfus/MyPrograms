"""
This file includes the hardcoded information that is used for the program.
"""

DEED_NAMES = {
    
    "property": {
        "brown": ("Mediterranean Avenue", "Baltic Avenue"),
        "light blue": ("Oriental Avenue", "Vermont Avenue", "Connecticut Avenue"),
        "magenta": ("St. Charles Place", "States Avenue", "Virginia Avenue"),
        "orange": ("St. James Place", "Tennessee Avenue", "New York Avenue"),
        "red": ("Kentucky Avenue", "Indiana Avenue", "Illinois Avenue"),
        "yellow": ("Atlantic Avenue", "Ventnor Avenue", "Marvin Gardens"),
        "green": ("Pacific Avenue", "North Carolina Avenue", "Pennsylvania Avenue"),
        "blue": ("Park Place", "Boardwalk")
    },

    "railroad": {
        "black": ("Reading Railroad", "Pennsylvania Railroad", "B. & O. Railroad", "Short Line Railroad")
    },

    "utility": {
        "white": ("Electric Company", "Water Works")
    }
}


POSITION_TO_TILE_MAPPING = {

    0 : {
        "name": "Go",
        "type": "Go"
    },

    1 : {
        "name": "Mediterranean Avenue",
        "type": "property"
    },

    2 : {
        "name": "Community Chest",
        "type": "Community Chest"
    },

    3 : {
        "name": "Baltic Avenue",
        "type": "property"
    },

    4 : {
        "name": "Income Tax",
        "type": "tax"
    },

    5 : {
        "name": "Reading Railroad",
        "type": "railroad"
    },

    6 : {
        "name": "Oriental Avenue",
        "type": "property"
    },

    7 : {
        "name": "Chance",
        "type": "Chance"
    },

    8 : {
        "name": "Vermont Avenue",
        "type": "property"
    },

    9 : {
        "name": "Connecticut Avenue",
        "type": "property"
    },

    10 : {
        "name": "Jail",
        "type": "Jail"
    },

    11 : {
        "name": "St. Charles Place",
        "type": "property"
    },

    12 : {
        "name": "Electric Company",
        "type": "utility"
    },

    13 : {
        "name": "States Avenue",
        "type": "property"
    },

    14 : {
        "name": "Virginia Avenue",
        "type": "property"
    },

    15 : {
        "name": "Pennsylvania Railroad",
        "type": "railroad"
    },

    16 : {
        "name": "St. James Place",
        "type": "property"
    },

    17 : {
        "name": "Community Chest",
        "type": "Community Chest"
    },

    18 : {
        "name": "Tennessee Avenue",
        "type": "property"
    },

    19 : {
        "name": "New York Avenue",
        "type": "property"
    },

    20 : {
        "name": "Free Parking",
        "type": "Free Parking"
    },

    21 : {
        "name": "Kentucky Avenue",
        "type": "property"
    },

    22 : {
        "name": "Chance",
        "type": "Chance"
    },

    23 : {
        "name": "Indiana Avenue",
        "type": "property"
    },

    24 : {
        "name": "Illinois Avenue",
        "type": "property"
    },

    25 : {
        "name": "B. & O. Railroad",
        "type": "railroad"
    },

    26 : {
        "name": "Atlantic Avenue",
        "type": "property"
    },

    27 : {
        "name": "Ventnor Avenue",
        "type": "property"
    },

    28 : {
        "name": "Water Works",
        "type": "utility"
    },

    29 : {
        "name": "Marvin Gardens",
        "type": "property"
    },

    30 : {
        "name": "Go to jail",
        "type": "Go to jail"
    },

    31 : {
        "name": "Pacific Avenue",
        "type": "property"
    },

    32 : {
        "name": "North Carolina Avenue",
        "type": "property"
    },

    33 : {
        "name": "Community Chest",
        "type": "Community Chest"
    },

    34 : {
        "name": "Pennsylvania Avenue",
        "type": "property"
    },

    35 : {
        "name": "Short Line Railroad",
        "type": "railroad"
    },

    36 : {
        "name": "Chance",
        "type": "Chance",
    },

    37 : {
        "name": "Park Place",
        "type": "property"
    },

    38 : {
        "name": "Luxury Tax",
        "type": "tax"
    },

    39 : {
        "name": "Boardwalk",
        "type": "property"
    },
}


DEED_INFORMATION = {

    "property": {
        "Mediterranean Avenue": {
            "set color": "brown",
            "price": 60,
            "house price": 50,
            "rent": [2, 10, 30, 90, 160, 250]
        },

        "Baltic Avenue": {
            "set color": "brown",
            "price": 60,
            "house price": 50,
            "rent": [4, 20, 60, 180, 320, 450]
        },

        "Oriental Avenue": {
            "set color": "light blue",
            "price": 100,
            "house price": 50,
            "rent": [6, 30, 90, 270, 400, 550]
        },

        "Vermont Avenue": {
            "set color": "light blue",
            "price": 100,
            "house price": 50,
            "rent": [6, 30, 90, 270, 400, 550]
        },

        "Connecticut Avenue": {
            "set color": "light blue",
            "price": 120,
            "house price": 50,
            "rent": [8, 40, 100, 300, 450, 600]
        },

        "St. Charles Place": {
            "set color": "magenta",
            "price": 140,
            "house price": 100,
            "rent": [10, 50, 150, 450, 625, 750]
        },

        "States Avenue": {
            "set color": "magenta",
            "price": 140,
            "house price": 100,
            "rent": [10, 50, 150, 450, 625, 750]
        },

        "Virginia Avenue": {
            "set color": "magenta",
            "price": 160,
            "house price": 100,
            "rent": [12, 60, 180, 500, 700, 900]
        },

        "St. James Place": {
            "set color": "orange",
            "price": 180,
            "house price": 100,
            "rent": [12, 60, 180, 500, 700, 900]
        },

        "Tennessee Avenue": {
            "set color": "orange",
            "price": 180,
            "house price": 100,
            "rent": [14, 70, 200, 550, 750, 950]
        },

        "New York Avenue": {
            "set color": "orange",
            "price": 200,
            "house price": 100,
            "rent": [16, 80, 220, 600, 800, 1000]
        },

        "Kentucky Avenue": {
            "set color": "red",
            "price": 220,
            "house price": 150,
            "rent": [18, 90, 250, 700, 875, 1050]
        },

        "Indiana Avenue": {
            "set color": "red",
            "price": 220,
            "house price": 150,
            "rent": [18, 90, 250, 700, 875, 1050]
        },

        "Illinois Avenue": {
            "set color": "red",
            "price": 240,
            "house price": 150,
            "rent": [20, 100, 300, 750, 925, 1100]
        },

        "Atlantic Avenue": {
            "set color": "yellow",
            "price": 260,
            "house price": 150,
            "rent": [22, 110, 330, 800, 975, 1150]
        },

        "Ventnor Avenue": {
            "set color": "yellow",
            "price": 260,
            "house price": 150,
            "rent": [22, 110, 330, 800, 975, 1150]
        },

        "Marvin Gardens": {
            "set color": "yellow",
            "price": 280,
            "house price": 150,
            "rent": [24, 120, 360, 850, 1025, 1200]
        },

        "Pacific Avenue": {
            "set color": "green",
            "price": 300,
            "house price": 200,
            "rent": [26, 130, 390, 900, 1100, 1275]
        },

        "North Carolina Avenue": {
            "set color": "green",
            "price": 300,
            "house price": 200,
            "rent": [26, 130, 390, 900, 1100, 1275]
        },

        "Pennsylvania Avenue": {
            "set color": "green",
            "price": 320,
            "house price": 200,
            "rent": [28, 150, 450, 1000, 1200, 1400]
        },

        "Park Place": {
            "set color": "blue",
            "price": 350,
            "house price": 200,
            "rent": [35, 175, 500, 1100, 1300, 1500]
        },

        "Boardwalk": {
            "set color": "blue",
            "price": 400,
            "house price": 200,
            "rent": [50, 200, 600, 1400, 1700, 2000]
        },
    },

    "railroad": {
        "Reading Railroad": {
            "set color": "black",
            "price": 200
        },

        "Pennsylvania Railroad": {
            "set color": "black",
            "price": 200
        },

        "B. & O. Railroad": {
            "set color": "black",
            "price": 200
        },

        "Short Line Railroad": {
            "set color": "black",
            "price": 200
        }
    },

    "utility": {
        "Electric Company": {
            "set color": "white",
            "price": 150
        },

        "Water Works": {
            "set color": "white",
            "price": 150
        }
    }
}


DEED_TO_POSITION_MAPPING = {
    "Mediterranean Avenue": 1,
    "Baltic Avenue": 3,
    "Reading Railroad": 5,
    "Oriental Avenue": 6,
    "Vermont Avenue": 8,
    "Connecticut Avenue": 9,
    "St. Charles Place": 11,
    "Electric Company": 12,
    "States Avenue": 13,
    "Virginia Avenue": 14,
    "Pennsylvania Railroad": 15,
    "St. James Place": 16,
    "Tennessee Avenue": 18,
    "New York Avenue": 19,
    "Kentucky Avenue": 21,
    "Indiana Avenue": 23,
    "Illinois Avenue": 24,
    "B. & O. Railroad": 25,
    "Atlantic Avenue": 26,
    "Ventnor Avenue": 27,
    "Water Works": 28,
    "Marvin Gardens": 29,
    "Pacific Avenue": 31,
    "North Carolina Avenue": 32,
    "Pennsylvania Avenue": 34,
    "Short Line Railroad": 35,
    "Park Place": 37,
    "Boardwalk": 39
}


COMMUNITY_CHEST_CARDS = {
    "transport": {
        0: {
            "name": "Advance to Go",
            "description": "",
            "parameter": 0
        },
    },

    "fee": {
        0: {
            "name": "Doctor's fees",
            "description": "Pay $50.",
            "parameter": 50
        },

        1: {
            "name": "Hospital Fees",
            "description": "Pay $50.",
            "parameter": 50
        },

        2: {
            "name": "School fees",
            "description": "Pay $50.",
            "parameter": 50
        }
    },

    "property fee": {
        0: {
            "name": "You are assessed for street repairs.",
            "description": "Pay $40 per house and $115 per hotel you own.",
            "parameter": (40, 115)
        }
    },

    "gift": {
        0: {
            "name": "Bank error in your favor",
            "description": "Collect $200.",
            "parameter": 200
        },

        1: {
            "name": "Sale of stock",
            "description": "Collect $50.",
            "parameter": 50
        },

        2: {
            "name": "Holiday Fund matures",
            "description": "Receive $100.",
            "parameter": 100
        },

        3: {
            "name": "Income tax refund",
            "description": "Collect $20.",
            "parameter": 10
        },

        4: {
            "name": "Life insurance matures",
            "description": "Collect $100.",
            "parameter": 100
        },

        5: {
            "name": "Consultancy fee",
            "description": "Receive $25.",
            "parameter": 25
        },

        6: {
            "name": "You have won second prize in a beauty contest",
            "description": "Collect $10",
            "parameter": 10
        },

        7: {
            "name": "Receive inheritance",
            "description": "Collect $100",
            "parameter": 100
        }
    },

    "group fee": {
        0: {
            "name": "Grand Opera Night",
            "description": "Collect $50 from every player for opening night seats.",
            "parameter": 50
        }
    },

    "jail": {
        0: {
            "name": "Get out of Jail Free.",
            "description": "This card may be kept until needed or traded.",
            "parameter": ""
        },

        1: {
            "name": "Go to Jail.",
            "description": "Go directly to jail. Do not pass Go, Do not collect $200.",
            "parameter": ""
        }
    }
}


CHANCE_CARDS = {
    "transport": {
        0: {
            "name": "Advance to 'Go'.",
            "description": "",
            "parameter": 0
        },

        1: {
            "name": "Advance to Illinois Avenue.",
            "description": "If you pass Go, collect $200.",
            "parameter": 24
        },

        2: {
            "name": "Advance to St. Charles Place.",
            "description": "If you pass Go, collect $200.",
            "parameter": 16
        },

        3: {
            "name": "Advance to the nearest Utility.",
            "description": "If unowned, you may buy it from the Bank. If owned, throw dice and pay owner a total 10 times the amount thrown.",
            "parameter": "Utility"
        },

        4: {
            "name": "Advance to the nearest Railroad.",
            "description": "If unowned, you may buy it from the Bank. If owned, pay owner twice the rent to which they are otherwise entitled.",
            "parameter": "Railroad"
        },

        5: {
            "name": "Take a trip to Reading Railroad.",
            "description": "If you pass Go, collect $200.",
            "parameter": 5
        },

        6: {
            "name": "Advance to Boardwalk.",
            "description": "",
            "parameter": 39
        }
    },

    "move back": {
        0: {
            "name": "Go back 3 spaces",
            "description": "",
            "parameter": 3
        }
    },

    "group fee": {
        0: {
            "name": "You have been elected Chairman of the Board.",
            "description": "Pay each player $50.",
            "parameter": 50
        }
    },

    "property fee": {
        0: {
            "name": "Make general repairs on all your property.",
            "description": "For each house pay $25, For each hotel pay $100.",
            "parameter": (25, 100)
        }
    },

    "gift": {
        0: {
            "name": "Bank dividend",
            "description": "Collect $50.",
            "parameter": 50
        },

        1: {
            "name": "You building loan matures.",
            "description": "Collect $150.",
            "parameter": 150
        }
    },

    "jail": {
        0: {
            "name": "Get out of Jail free",
            "description": "This card may be kept until needed or traded.",
            "parameter": ""
        },

        1: {
            "name": "Go to Jail.",
            "description": "Go directly to Jail. Do not pass GO, do not collect $200.",
            "parameter": ""
        }
    }
}
"""
Layout - where the furniture and the seats are in Scene 2 (shared by Scene2 and Scene2b,
so the table looks exactly the same in both).

World is 900 x 500, floor line is y = 75.
Item(x, y, w, h): x, y = CENTRE of the picture, w, h = its size.
"""
import arcade

from Objects.Scene2.Item import Chair, Table, Lamp, Candle

FLOOR_Y = 75
TABLE_TOP_Y = 184            # top surface of the table

# the chair is pushed right up to the table's left edge, the lamp sits on the far (right) end
CHAIR = (334, 131, 143, 167)
TABLE = (462, 130, 200, 120)
LAMP = (535, 225, 62, 105)
CANDLE = (487, 195, 36, 40)
MENU_ON_TABLE = (432, 202, 58, 56)

# where Sam sits for "how many people?" -> answer 1, 2, 3 (3 = 3 or more).
# Only one chair for now, so all three point at it. Add new places here later.
#   x, y = centre of the seated Sam picture
SEATS = {
    1: (343, 170),
    2: (343, 170),
    3: (343, 170),
}


def seat_for(people):
    """1 -> seat 1, 2 -> seat 2, 3 or more -> seat 3."""
    return SEATS[max(1, min(people, 3))]


def make_furniture():
    """Back -> front draw order."""
    furniture = arcade.SpriteList()
    furniture.append(Chair(*CHAIR))
    return furniture


def make_table():
    """The table + things on it, drawn IN FRONT of Sam so his knees go under it."""
    table = arcade.SpriteList()
    table.append(Table(*TABLE))
    table.append(Lamp(*LAMP))
    table.append(Candle(*CANDLE))
    return table

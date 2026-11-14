"""
Layout - the furniture pictures (Scene2 uses CHAIR, TABLE, LAMP, CANDLE, CEILING_LIGHT) and the
floor plan of the SEATED side view (Scene3 uses MENU_ON_TABLE from it).

World is 900 x 500, floor line is y = 75.
Every piece is (x, bottom, height): x = centre, bottom = where it stands, height on screen.
The width follows from the picture's own shape, so nothing gets stretched.
"""
import arcade

from Objects.Scene2.Common import load_pic

PIC = "Assets/Scene2_Object/"
# your furniture drawings (empty borders trimmed when loaded)
CHAIR = load_pic(PIC + "Chair.png")
TABLE = load_pic(PIC + "Table.png")
LAMP = load_pic(PIC + "Lamp.png")
CANDLE = load_pic(PIC + "Candle.png")
CEILING_LIGHT = load_pic(PIC + "Ceiling_light.png")

WALL = (40, 66, 56)          # deep bistro green
FLOOR = (104, 70, 48)        # wooden floor
WALL_Y = 205                 # where the floor meets the back wall (seated view)

FLOOR_Y = 75
TABLE_TOP_Y = 200            # top surface of Sam's table

# Sam's table: chair on the left, table, lamp + candle on top
CHAIR_AT = (300, FLOOR_Y, 170)
TABLE_AT = (425, FLOOR_Y, 150)
LAMP_AT = (470, TABLE_TOP_Y - 6, 80)
CANDLE_AT = (440, TABLE_TOP_Y - 2, 26)
MENU_ON_TABLE = (398, TABLE_TOP_Y + 14, 58, 56)

# other tables further back (smaller + darker = far away): x of each table set
BACK_SETS = (100, 640, 815)
BACK_SCALE = 0.55
# ceiling lights hanging from the top edge: x of each light
LIGHTS = (130, 400, 640)

# where Sam sits for "how many people?" -> answer 1, 2, 3 (3 = 3 or more).
# Only one table for Sam for now, so all three point at it. Add new places here later.
#   x, y = centre of the seated Sam picture
SEATS = {
    1: (318, 170),
    2: (318, 170),
    3: (318, 170),
}


def seat_for(people):
    """1 -> seat 1, 2 -> seat 2, 3 or more -> seat 3."""
    return SEATS[max(1, min(people, 3))]


# one picture standing on `bottom`, `h` tall, its shape kept; darker when `shade` < 255
def _put(sprites, tex, x, bottom, h, shade=255):
    s = arcade.Sprite(tex, scale=h / tex.height, center_x=x)
    s.bottom = bottom
    s.color = (shade, shade, shade)
    sprites.append(s)


def make_furniture():
    """Sam's chair (drawn BEHIND Sam)."""
    furniture = arcade.SpriteList()
    _put(furniture, CHAIR, *CHAIR_AT)
    return furniture


def make_table():
    """Sam's table + things on it, drawn IN FRONT of Sam so his knees go under it."""
    table = arcade.SpriteList()
    for tex, at in ((TABLE, TABLE_AT), (LAMP, LAMP_AT), (CANDLE, CANDLE_AT)):
        _put(table, tex, *at)
    return table


def make_backdrop():
    """Tables further back and the ceiling lights, so it looks like a real bistro."""
    back = arcade.SpriteList()
    k = BACK_SCALE
    for x in BACK_SETS:
        _put(back, CHAIR, x - 55, WALL_Y - 40, CHAIR_AT[2] * k, 170)
        _put(back, TABLE, x + 25, WALL_Y - 42, TABLE_AT[2] * k, 170)
        _put(back, LAMP, x + 45, WALL_Y - 42 + (TABLE_TOP_Y - FLOOR_Y) * k, LAMP_AT[2] * k, 170)
    for x in LIGHTS:
        _put(back, CEILING_LIGHT, x, 500 - 95, 95)
    return back


def draw_walls():
    """Back wall + wooden floor behind everything."""
    arcade.draw_lrbt_rectangle_filled(0, 900, WALL_Y, 500, WALL)
    arcade.draw_lrbt_rectangle_filled(0, 900, 0, WALL_Y, FLOOR)

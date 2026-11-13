"""
Common - small things more than one Scene 2 file uses.

    Button       the rectangle buttons (menu: Open / Close / Done, iPad game: Retry / Continue)
    ease_in_out  smooth start + smooth stop for animations (0..1 -> 0..1)
    lerp         a value part of the way from a to b
    trim         open a picture without its empty see-through border
    load_pic     the same, ready to draw (arcade texture)
    draw_hint    the pulsing brown hint pill in the lower left
"""
import math

import arcade
from PIL import Image

from Objects.Scene2.ChatBubble import NAME_BOX


# smooth 0..1 -> 0..1 curve (slow at the start and the end), used by the iPad and the menu book
def ease_in_out(t):
    return (1 - math.cos(math.pi * t)) / 2


# the value t of the way from a to b (t = 0 -> a, t = 1 -> b), used by the iPad animations
def lerp(a, b, t):
    return a + (b - a) * t


# open a picture and cut off its empty see-through border (the drawings have big empty margins)
def trim(path):
    img = Image.open(path).convert("RGBA")
    return img.crop(img.getchannel("A").getbbox())


# a trimmed picture as an arcade texture, ready to draw
def load_pic(path):
    return arcade.Texture(trim(path))


# brown pill picture (NameBox3.png) behind a hint text in the lower left, gently pulsing
def draw_hint(text, t):
    glow = (math.sin(t * 4) + 1) / 2                      # 0..1
    arcade.draw_texture_rect(NAME_BOX, arcade.LBWH(14, 14, text.content_width + 40, 32), alpha=int(170 + 85 * glow))
    text.draw()


class Button:
    """Rectangle + outline + text. Look is set by the colours passed in."""

    def __init__(self, text, x, y, w, h, fill, hover_fill, outline, text_color, text_size,
                 shadow=False, visible=True):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.fill, self.hover_fill, self.outline = fill, hover_fill, outline
        self.shadow = shadow
        self.visible = visible
        self.hover = False
        self.label = arcade.Text(text, x, y, text_color, text_size,
                                 anchor_x="center", anchor_y="center", bold=True)

    def contains(self, px, py):
        return (self.visible and abs(px - self.x) <= self.w / 2
                and abs(py - self.y) <= self.h / 2)

    def draw(self):
        if not self.visible:
            return
        l, r = self.x - self.w / 2, self.x + self.w / 2
        b, t = self.y - self.h / 2, self.y + self.h / 2
        if self.shadow:
            arcade.draw_lrbt_rectangle_filled(l + 3, r + 3, b - 3, t - 3, (0, 0, 0, 90))
        arcade.draw_lrbt_rectangle_filled(l, r, b, t, self.hover_fill if self.hover else self.fill)
        arcade.draw_lrbt_rectangle_outline(l, r, b, t, self.outline, 2)
        self.label.draw()

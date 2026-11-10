"""
Common - small things more than one Scene 2 file uses.

    Button       the rectangle buttons (menu: Open / Close / Done, iPad game: Retry / Continue)
    ease_in_out  smooth start + smooth stop for animations (0..1 -> 0..1)
"""
import math

import arcade


# smooth 0..1 -> 0..1 curve (slow at the start and the end), used by the iPad and the menu book
def ease_in_out(t):
    return (1 - math.cos(math.pi * t)) / 2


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

"""
MenuOrdering - hover + click-to-order for the dishes on the open MenuBook.

Effect ("Gold Pop"):
  hover  -> the dish lifts off the page (grows, drop shadow, glowing gold frame)
  click  -> the dish bounces, a gold ring bursts out with sparks,
            "-$25" flies up to the money HUD, and an "x2" badge counts repeat orders.

MenuBook owns one of these and feeds it mouse positions in WORLD coordinates.
"""
import math
import random

import arcade

# page, name, price, box = (x0, y0, x1, y1) as fractions of the page image (y measured from the TOP) , CLICKABLE RANGE
MENU_ITEMS = [
    ("food",      "Pizza",     10, (0.07, 0.18, 0.47, 0.57)),
    ("food",      "Burger",    25, (0.55, 0.18, 0.92, 0.57)),
    ("food",      "Gnocchi",   21, (0.07, 0.59, 0.47, 0.94)),
    ("food",      "Pasta",     12, (0.52, 0.59, 0.94, 0.94)),
    ("beverages", "Coffee",     9, (0.10, 0.19, 0.48, 0.53)),
    ("beverages", "Smoothies", 12, (0.57, 0.17, 0.92, 0.53)),
    ("beverages", "Kombucha",  18, (0.10, 0.52, 0.48, 0.91)),
    ("beverages", "Lassi",     10, (0.57, 0.52, 0.92, 0.91)),
]

GOLD = (230, 190, 90)
HOVER_SPEED = 10      # how fast the lift animation follows the mouse
POP_TIME = 0.6        # bounce length (s)
FLY_TIME = 0.75       # "-$25" flight to the HUD (s)


class Dish:
    def __init__(self, name, price, l, b, r, t, texture):
        self.name, self.price = name, price
        self.l, self.b, self.r, self.t = l, b, r, t
        self.cx, self.cy = (l + r) / 2, (b + t) / 2
        self.w, self.h = r - l, t - b
        self.sprite = arcade.Sprite(texture, center_x=self.cx, center_y=self.cy)
        self.sprite.visible = False
        self.hover_t = 0.0        # 0 = flat on page, 1 = fully lifted
        self.pop_t = None         # None = idle, else seconds since click
        self.count = 0            # times ordered
        self.badge = arcade.Text("", 0, 0, (40, 25, 5), 11,
                                 anchor_x="center", anchor_y="center", bold=True)

    def contains(self, x, y):
        return self.l <= x <= self.r and self.b <= y <= self.t


class MenuOrdering:
    def __init__(self, pages, on_order=None, target=(0, 0)):
        """
        pages:    {"food": (canvas_image, paper_box, world_left, world_top), ...}
                  paper_box = (px, py, pw, ph) of the paper inside the page canvas
        on_order: function(name, price) called on every order
        target:   world position the "-$25" text flies to (the HUD)
        """
        self.on_order = on_order
        self.target = target
        self.dishes = []
        self.dish_sprites = arcade.SpriteList()
        for page, name, price, (x0, y0, x1, y1) in MENU_ITEMS:
            canvas, (px, py, pw, ph), wl, wt = pages[page]
            cl, ct = px + x0 * pw, py + y0 * ph              # crop box in canvas pixels
            cr, cb = px + x1 * pw, py + y1 * ph
            crop = canvas.crop((int(cl), int(ct), int(cr), int(cb)))
            tex = arcade.Texture(crop, hash=f"dish_{name}")
            dish = Dish(name, price, wl + cl, wt - cb, wl + cr, wt - ct, tex)
            self.dishes.append(dish)
            self.dish_sprites.append(dish.sprite)

        self.mouse = (-1, -1)
        self.hovered = None
        self.rings = []     # [x, y, age]
        self.sparks = []    # [x, y, vx, vy, age, life]
        self.flyers = []    # [Text, x0, y0, age]

    # ------------------------------------------------------------ input
    def set_mouse(self, x, y):
        self.mouse = (x, y)

    def dish_at(self, x, y):
        for d in self.dishes:
            if d.contains(x, y):
                return d
        return None

    def order(self, dish):
        dish.count += 1
        dish.pop_t = 0.0
        self.rings.append([dish.cx, dish.cy, 0.0])
        for _ in range(16):
            a = random.uniform(0, 2 * math.pi)
            v = random.uniform(90, 200)
            self.sparks.append([dish.cx, dish.cy, math.cos(a) * v, math.sin(a) * v,
                                0.0, random.uniform(0.35, 0.6)])
        txt = arcade.Text(f"-${dish.price}", dish.cx, dish.cy, GOLD, 18,
                          anchor_x="center", anchor_y="center", bold=True)
        self.flyers.append([txt, dish.cx, dish.cy, 0.0])
        if self.on_order:
            self.on_order(dish.name, dish.price)

    # ------------------------------------------------------------ per frame
    def update(self, dt, active):
        """active = the Food/Beverages spread is open and not flipping."""
        self.hovered = self.dish_at(*self.mouse) if active else None
        for d in self.dishes:
            goal = 1.0 if d is self.hovered else 0.0
            d.hover_t += (goal - d.hover_t) * min(1.0, dt * HOVER_SPEED)
            bounce = 0.0
            if d.pop_t is not None:
                d.pop_t += dt
                k = d.pop_t
                bounce = 0.16 * math.exp(-5 * k) * math.cos(16 * k)   # springy wobble
                if k >= POP_TIME:
                    d.pop_t = None
            d.sprite.scale = 1 + 0.06 * d.hover_t + bounce
            d.sprite.visible = active and (d.hover_t > 0.01 or d.pop_t is not None)

        for ring in self.rings:
            ring[2] += dt
        self.rings = [r for r in self.rings if r[2] < 0.5]

        for s in self.sparks:
            s[0] += s[2] * dt
            s[1] += s[3] * dt
            s[3] -= 300 * dt          # a little gravity
            s[4] += dt
        self.sparks = [s for s in self.sparks if s[4] < s[5]]

        tx, ty = self.target
        for f in self.flyers:
            f[3] += dt
            t = min(1.0, f[3] / FLY_TIME)
            e = 1 - (1 - t) ** 3                              # ease-out
            txt, x0, y0 = f[0], f[1], f[2]
            txt.x = x0 + (tx - x0) * e
            txt.y = y0 + (ty - y0) * e + 60 * math.sin(math.pi * t)   # arc upward
            txt.color = (*GOLD, int(255 * (1 - max(0.0, t - 0.7) / 0.3)))
        self.flyers = [f for f in self.flyers if f[3] < FLY_TIME]

    # ------------------------------------------------------------ drawing
    def draw(self, active):
        if active:
            for d in self.dishes:                 # shadow under lifted dishes
                h = max(d.hover_t, 1.0 if d.pop_t is not None else 0.0)
                if d.sprite.visible and h > 0.01:
                    sw, sh = d.w * d.sprite.scale_x, d.h * d.sprite.scale_y
                    arcade.draw_lrbt_rectangle_filled(
                        d.cx - sw / 2 + 6, d.cx + sw / 2 + 6, d.cy - sh / 2 - 7, d.cy + sh / 2 - 7,
                        (40, 25, 10, int(90 * h)))
            self.dish_sprites.draw()
            for d in self.dishes:                 # glowing gold frame
                if d.sprite.visible and d.hover_t > 0.01:
                    sw, sh = d.w * d.sprite.scale_x, d.h * d.sprite.scale_y
                    a = int(255 * d.hover_t)
                    l, r, b, t = d.cx - sw / 2, d.cx + sw / 2, d.cy - sh / 2, d.cy + sh / 2
                    arcade.draw_lrbt_rectangle_outline(l - 3, r + 3, b - 3, t + 3, (*GOLD, a // 3), 6)
                    arcade.draw_lrbt_rectangle_outline(l, r, b, t, (*GOLD, a), 2)
            for d in self.dishes:                 # "x2" badge for repeat orders
                if d.count > 0:
                    bx, by = d.r - 8, d.t - 8
                    arcade.draw_circle_filled(bx, by, 11, GOLD)
                    arcade.draw_circle_outline(bx, by, 11, (120, 85, 20), 2)
                    d.badge.text = f"x{d.count}"
                    d.badge.x, d.badge.y = bx, by
                    d.badge.draw()

        for x, y, age in self.rings:              # expanding gold ring
            t = age / 0.5
            arcade.draw_circle_outline(x, y, 15 + 70 * t, (*GOLD, int(220 * (1 - t))), 4 * (1 - t) + 1)
        for x, y, _, _, age, life in self.sparks:  # sparks
            t = age / life
            arcade.draw_circle_filled(x, y, 3 * (1 - t) + 1, (255, 215, 120, int(255 * (1 - t))))
        for f in self.flyers:                     # "-$25" flying to the HUD
            f[0].draw()

"""
MoneyHUD - money display in the top-right corner.

    hud = MoneyHUD(right=890, top=490, start=100)
    hud.spend(25, "Burger")     # money -> 75, number counts down, panel pulses
    hud.update(dt); hud.draw()

spend() also takes the amount off BaseView.MONEY (the money shared by all scenes).
Money is allowed to go below zero (shown in red, e.g. -$16).
"""
import arcade

import BaseView

TEXT = (240, 225, 190)
NEGATIVE = (255, 110, 100)
PANEL = (22, 42, 32)
GOLD = (205, 175, 110)


class MoneyHUD:
    def __init__(self, right, top, start=100, w=150, h=46):
        self.money = start            # real value
        self.shown = float(start)     # value on screen (animates toward self.money)
        self.right, self.top, self.w, self.h = right, top, w, h
        self.cx, self.cy = right - w / 2, top - h / 2
        self.coin_x = right - w + 24
        self.pulse = 0.0              # 1 right after spending, fades to 0

        self.label = arcade.Text(f"${start}", self.cx + 14, self.cy, TEXT, 20,
                                 anchor_x="center", anchor_y="center", bold=True)
        self.coin = arcade.Text("$", self.coin_x, self.cy, (60, 40, 5), 15,
                                anchor_x="center", anchor_y="center", bold=True)
        self.toast = arcade.Text("", right, top - h - 16, TEXT, 12,
                                 anchor_x="right", anchor_y="center")
        self.toast_t = 0.0
        self.locked = False           # True after "Done": the amount is final
        self.paid = arcade.Text("PAID", right - 4, top - h - 14, (230, 190, 90), 11,
                                anchor_x="right", anchor_y="center", bold=True)

    @property
    def target_pos(self):
        """Where the flying '-$25' text should land."""
        return self.cx, self.cy

    def lock(self):
        """Freeze the amount (after the order is finished)."""
        self.locked = True
        self.shown = self.money
        self.toast_t = 0.0

    def spend(self, amount, name=""):
        if self.locked:
            return
        self.money -= amount
        BaseView.BaseView.MONEY -= amount     # the shared wallet, so the next scenes see the real amount
        self.pulse = 1.0
        if name:
            self.toast.text = f"{name} ordered  -${amount}"
            self.toast_t = 2.0

    def update(self, dt):
        # count down smoothly instead of jumping
        self.shown += (self.money - self.shown) * min(1.0, dt * 6)
        if abs(self.money - self.shown) < 0.5:
            self.shown = self.money
        self.pulse = max(0.0, self.pulse - dt * 2.5)
        self.toast_t = max(0.0, self.toast_t - dt)

        v = round(self.shown)
        self.label.text = f"${v}" if v >= 0 else f"-${-v}"
        self.label.color = TEXT if v >= 0 else NEGATIVE

    def draw(self):
        p = self.pulse
        g = 6 * p                                     # panel grows a little on spend
        l, r = self.right - self.w - g, self.right + g
        b, t = self.top - self.h - g, self.top + g
        flash = (180, 140, 60) if self.money >= 0 else (160, 40, 40)
        col = tuple(int(PANEL[i] + (flash[i] - PANEL[i]) * p * 0.6) for i in range(3))

        arcade.draw_lrbt_rectangle_filled(l + 3, r + 3, b - 3, t - 3, (0, 0, 0, 90))
        arcade.draw_lrbt_rectangle_filled(l, r, b, t, col)
        arcade.draw_lrbt_rectangle_outline(l, r, b, t, GOLD, 2)
        arcade.draw_circle_filled(self.coin_x, self.cy, 13, (220, 180, 80))
        arcade.draw_circle_outline(self.coin_x, self.cy, 13, (150, 110, 30), 2)
        self.coin.draw()
        self.label.draw()

        if self.locked:
            self.paid.draw()
        elif self.toast_t > 0:
            a = min(1.0, self.toast_t / 0.5)              # fade out in the last 0.5 s
            tw = self.toast.content_width
            ty = self.toast.y
            arcade.draw_lrbt_rectangle_filled(self.right - tw - 10, self.right + 2, ty - 10, ty + 10,
                                              (*PANEL, int(220 * a)))
            self.toast.x = self.right - 4
            self.toast.color = (*TEXT, int(255 * a))
            self.toast.draw()

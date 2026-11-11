"""
Scene2 - inside the bistro.

Flow (self.phase):
    walk_in   fade in, Sam walks in from the left
    greet     waiter: "Welcome... how many people?"
    answer    Sam's bubble with 1 / 2 / 3+ buttons (click, or press 1 / 2 / 3)
    reply     Sam answers, waiter says "Right this way"
    to_seat   Sam walks to his seat (Layout.SEATS: 1, 2, 3 = 3 or more) and sits down
    seated    'Press "M" for MENU' reminder in the lower left
    menu      menu book -> order -> Done -> fade to Scene2b (iPad game)
"""
import math

import arcade
import arcade.gui
import BaseView
from Objects.Scene2.MenuBook import MenuBook
from Objects.Scene2.Layout import make_furniture, make_table, seat_for, MENU_ON_TABLE
from Objects.Scene2.Customer import Customer
from Objects.Scene2.ChatBubble import ChatBubble, FONT, NAME_BOX
from UIComponents.MoneyHUD import MoneyHUD
from SoundManager import SoundManager

FADE_TIME = 0.7   # seconds to fade to black after pressing Done / fade in at the start
BUBBLE_HOLD = 1.1   # seconds a speech bubble stays after its text is fully typed

# ---- waiter (no art yet: set WAITER_IMAGE when it's drawn, the bubble already points at him)
WAITER_IMAGE = None              # e.g. "Assets/characters/waiter/idle.png"
WAITER_POS = (720, 185)          # centre of the waiter picture
WAITER_SIZE = (120, 220)
WAITER_HEAD = (720, 300)         # where the waiter's speech bubble points

SAM_START_X = -80                # off screen, left (the door)
GREET_X = 190                    # where Sam stops to talk to the waiter

SAM_REPLIES = {1: "Just me, thanks.", 2: "Two of us, please.", 3: "Three or more of us!"}


class Scene2(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        # ---- room (Objects/Scene2/Layout.py): chair behind Sam, table in front of him
        self.furniture = make_furniture()
        self.table = make_table()
        self.sam = Customer(SAM_START_X)
        self.sam.walk_to(GREET_X)

        self.waiter_list = arcade.SpriteList()
        if WAITER_IMAGE:
            waiter = arcade.Sprite(WAITER_IMAGE)
            waiter.center_x, waiter.center_y = WAITER_POS
            waiter.width, waiter.height = WAITER_SIZE
            self.waiter_list.append(waiter)

        # money HUD in the top-right corner of the world
        # NOTE: the game world is WORLD_W x WORLD_H (900x500, see BaseView), NOT the window size
        self.money_hud = MoneyHUD(right=self.WORLD_W - 12, top=self.WORLD_H - 10, start=100)

        self.menu_book = MenuBook(*MENU_ON_TABLE,           # lies on the table, hidden until "M"
                                  screen_w=self.WORLD_W,
                                  screen_h=self.WORLD_H,
                                  on_order=self.on_order,
                                  order_target=self.money_hud.target_pos,
                                  on_done=self.on_done)
        self.table.append(self.menu_book)

        self.phase = "walk_in"
        self.people = 1
        self.bubble = None
        self.bubble_hold = 0.0
        self.t = 0.0                  # time in the scene (fade-in, hint pulse)
        self.hand_cursor = False
        self.fade_t = None            # None = no fade, else seconds since Done was pressed
        self.hint = arcade.Text('Press  "M"  for MENU', 34, 30, (255, 241, 214), 13,
                                font_name=FONT, anchor_y="center", bold=True)

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    # ------------------------------------------------------------ speech
    def say(self, who, text, choices=None):
        if who == "waiter":
            x, y, sound = WAITER_HEAD[0], WAITER_HEAD[1], SoundManager.waiter
        else:
            (x, y), sound = self.sam.head, SoundManager.sam
        self.bubble = ChatBubble(text, x, y, name=who.capitalize(), choices=choices, sound=sound)
        self.bubble_hold = 0.0

    def bubble_finished(self):
        return self.bubble is not None and self.bubble.done and self.bubble_hold >= BUBBLE_HOLD

    def answer(self, people):
        """Sam picked 1, 2 or 3 (= 3 or more)."""
        self.people = people
        self.phase = "reply"
        self.say("sam", SAM_REPLIES[people])

    # ------------------------------------------------------------ update
    def on_update(self, dt):
        self.t += dt
        self.sam.update(dt)
        self.table.update(dt)         # calls update(dt) on every sprite, incl. MenuBook
        self.money_hud.update(dt)
        if self.bubble:
            self.bubble.update(dt)
            if self.bubble.done and not self.bubble.choices:
                self.bubble_hold += dt

        if self.phase == "walk_in" and self.sam.arrived:
            self.phase = "greet"
            self.say("waiter", "Welcome to Gourmet Bar! How many people?")
        elif self.phase == "greet" and self.bubble_finished():
            self.phase = "answer"
            self.say("sam", "A table for...", choices=["1", "2", "3+"])
        elif self.phase == "reply" and self.bubble_finished():
            self.phase = "to_seat"
            self.say("waiter", "Right this way, please!")
            self.sam.walk_to(seat_for(self.people)[0])
        elif self.phase == "to_seat" and self.sam.arrived:
            self.sam.sit_at(*seat_for(self.people))
            self.phase = "seated"

        if self.phase in ("seated", "menu") and self.bubble_finished():
            self.bubble = None        # last bubble fades away once Sam is seated

        if self.fade_t is not None:
            self.fade_t += dt
            if self.fade_t >= FADE_TIME:
                self.go_to_next_scene()

    # ------------------------------------------------------------ menu
    def on_done(self):
        """Done pressed: lock the money and fade out to the iPad scene."""
        if self.fade_t is None:
            self.money_hud.lock()
            self.fade_t = 0.0
            self.window.set_mouse_cursor(None)

    def go_to_next_scene(self):
        from Scene2b import Scene2b   # imported here to avoid a circular import
        self.fade_t = None
        self.window.show_view(Scene2b(self.backgroundColor,
                                      money=self.money_hud.money,
                                      orders=self.menu_book.ordered_items(),
                                      people=self.people))

    def on_order(self, name, price):
        """Called by the menu when a dish is clicked."""
        self.money_hud.spend(price, name)

    # ------------------------------------------------------------ drawing
    def on_draw(self):
        super().on_draw()
        self.furniture.draw()          # chair
        self.waiter_list.draw()
        self.sam.draw()
        self.table.draw()              # table, lamp, candle, menu book (in front of Sam's knees)
        if self.bubble:
            self.bubble.draw()
        if self.phase == "seated":
            self.draw_hint()
        self.menu_book.draw_overlay()  # open book + Open/Close buttons on top
        self.money_hud.draw()          # HUD last, so it is never dimmed

        # black fade: from black at the start, to black after Done (0 = clear, 1 = black)
        fade = max(1 - self.t / FADE_TIME, 0 if self.fade_t is None else min(1.0, self.fade_t / FADE_TIME))
        if fade > 0:
            arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, int(255 * fade)))
        self.ui_manager.draw()

    def draw_hint(self):
        """'Press "M" for MENU' pill in the lower left, gently pulsing."""
        glow = (math.sin(self.t * 4) + 1) / 2                      # 0..1
        # brown pill picture (Assets/dialogue/NameBox3.png) stretched behind the text, fading in and out
        arcade.draw_texture_rect(NAME_BOX, arcade.LBWH(14, 14, 206, 32), alpha=int(170 + 85 * glow))
        self.hint.draw()

    # ------------------------------------------------------------ input
    def on_key_press(self, key, modifiers):
        if self.fade_t is not None:    # ignore input while fading out
            return
        if self.phase == "answer" and key in (arcade.key.KEY_1, arcade.key.KEY_2, arcade.key.KEY_3) \
                and self.bubble.done:
            self.answer({arcade.key.KEY_1: 1, arcade.key.KEY_2: 2, arcade.key.KEY_3: 3}[key])
        elif key == arcade.key.SPACE and self.bubble:
            self.skip_bubble()
        elif self.phase == "seated" and key == arcade.key.M:
            self.phase = "menu"
            self.menu_book.deliver()   # later: the waiter brings it
            self.menu_book.open()
        self.menu_book.on_key_press(key)

    def skip_bubble(self):
        """Space / click: finish the typing, or move on to the next line."""
        if not self.bubble.done:
            self.bubble.skip()
        elif not self.bubble.choices:
            self.bubble_hold = BUBBLE_HOLD

    def on_key_release(self, key, modifiers):
        return

    def on_mouse_motion(self, x, y, dx, dy):
        wx, wy = self.to_world(x, y)
        self.menu_book.on_mouse_motion(wx, wy)
        if self.bubble:
            self.bubble.on_mouse_motion(wx, wy)
        # hand cursor while pointing at a dish or an answer button
        over = self.menu_book.dish_at(wx, wy) is not None or (self.bubble and self.bubble.hover is not None)
        if over != self.hand_cursor:
            self.hand_cursor = over
            cursor = self.window.get_system_mouse_cursor(self.window.CURSOR_HAND) if over else None
            self.window.set_mouse_cursor(cursor)

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT or self.fade_t is not None:
            return
        wx, wy = self.to_world(x, y)
        if self.phase == "answer":
            i = self.bubble.choice_at(wx, wy)
            if i is not None:
                self.answer(i + 1)
                return
        if self.bubble and self.phase != "menu":
            self.skip_bubble()
        self.menu_book.on_mouse_press(wx, wy)

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.menu_book.on_mouse_release(*self.to_world(x, y))


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 2")
    window.show_view(Scene2(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()

"""
Scene2a - Sam is seated at his table (comes after Scene2, the 1st-person walk-in).

Flow (self.phase):
    seated    'Press "M" for MENU' reminder in the lower left
    menu      menu book -> order -> Done -> fade to Scene2b (iPad game)
"""
import arcade
import arcade.gui
import BaseView
from Objects.Scene2.MenuBook import MenuBook
from Objects.Scene2.Layout import make_furniture, make_table, make_backdrop, draw_walls, seat_for, MENU_ON_TABLE
from Objects.Scene2.Customer import Customer
from Objects.Scene2.ChatBubble import FONT
from Objects.Scene2.Common import draw_hint
from UIComponents.MoneyHUD import MoneyHUD

FADE_TIME = 0.7   # seconds to fade in at the start / fade to black after pressing Done


class Scene2a(BaseView.BaseView):
    def __init__(self, backgroundColor, people=1):
        super().__init__(backgroundColor)
        # ---- room (Objects/Scene2/Layout.py): back tables, chair behind Sam, table in front of him
        self.backdrop = make_backdrop()
        self.furniture = make_furniture()
        self.table = make_table()
        self.people = people
        self.sam = Customer(seat_for(people)[0])
        self.sam.sit_at(*seat_for(people))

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

        self.phase = "seated"
        self.t = 0.0                  # time in the scene (fade-in, hint pulse)
        self.hand_cursor = False
        self.fade_t = None            # None = no fade, else seconds since Done was pressed
        self.hint = arcade.Text('Press  "M"  for MENU', 34, 30, (255, 241, 214), 13,
                                font_name=FONT, anchor_y="center", bold=True)

    # ------------------------------------------------------------ update
    def on_update(self, dt):
        self.t += dt
        self.table.update(dt)         # calls update(dt) on every sprite, incl. MenuBook
        self.money_hud.update(dt)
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
        draw_walls()
        self.backdrop.draw()           # far tables + ceiling lights
        self.furniture.draw()          # Sam's chair
        self.sam.draw()
        self.table.draw()              # table, lamp, candle, menu book (in front of Sam's knees)
        if self.phase == "seated":
            draw_hint(self.hint, self.t)
        self.menu_book.draw_overlay()  # open book + Open/Close buttons on top
        self.money_hud.draw()          # HUD last, so it is never dimmed

        # black fade: from black at the start, to black after Done (0 = clear, 1 = black)
        fade = max(1 - self.t / FADE_TIME, 0 if self.fade_t is None else min(1.0, self.fade_t / FADE_TIME))
        if fade > 0:
            arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, int(255 * fade)))
        self.ui_manager.draw()

    # ------------------------------------------------------------ input
    def on_key_press(self, key, modifiers):
        if self.fade_t is not None:    # ignore input while fading out
            return
        if self.phase == "seated" and key == arcade.key.M:
            self.phase = "menu"
            self.menu_book.deliver()   # later: the waiter brings it
            self.menu_book.open()
        self.menu_book.on_key_press(key)

    def on_mouse_motion(self, x, y, dx, dy):
        wx, wy = self.to_world(x, y)
        self.menu_book.on_mouse_motion(wx, wy)
        # hand cursor while pointing at a dish
        over = self.menu_book.dish_at(wx, wy) is not None
        if over != self.hand_cursor:
            self.hand_cursor = over
            cursor = self.window.get_system_mouse_cursor(self.window.CURSOR_HAND) if over else None
            self.window.set_mouse_cursor(cursor)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT and self.fade_t is None:
            self.menu_book.on_mouse_press(*self.to_world(x, y))

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.menu_book.on_mouse_release(*self.to_world(x, y))


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 2a")
    window.show_view(Scene2a(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()

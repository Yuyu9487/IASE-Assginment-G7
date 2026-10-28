import arcade
import arcade.gui
import BaseView
import Images.img_transform as img_transform
from Objects.Scene2.Item import Ball, Chair, Table, Window, Lamp, Character, Bookshelf, Candle
from Objects.Scene2.MenuBook import MenuBook
from UIComponents.MoneyHUD import MoneyHUD

FADE_TIME = 0.7   # seconds to fade to black after pressing Done


class Scene2(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        self.Sprite_list = arcade.SpriteList()
        # ---- furniture (world is 900 x 500, floor line ~y=75). Drawn in this order: back -> front
        #      Item(x, y, w, h): x, y = CENTRE of the picture, w, h = its size
        self.Sprite_list.append(Chair(285, 131, 143, 167))   # left of the table, facing it
        self.Sprite_list.append(Table(450, 130, 200, 120))   # tabletop surface is at y ~ 178
        self.Sprite_list.append(Lamp(385, 225, 62, 105))     # on the table, left end
        self.Sprite_list.append(Candle(522, 195, 36, 40))    # on the table, right end


        # menu book lying on the table (tweak x, y, w, h to fit your table art)
        # NOTE: the game world is WORLD_W x WORLD_H (900x500, see BaseView), NOT the window size
        # money HUD in the top-right corner of the world
        self.money_hud = MoneyHUD(right=self.WORLD_W - 12, top=self.WORLD_H - 10, start=100)

        self.menu_book = MenuBook(462, 202, 58, 56,           # on the table, middle
                                  screen_w=self.WORLD_W,
                                  screen_h=self.WORLD_H,
                                  on_order=self.on_order,
                                  order_target=self.money_hud.target_pos,
                                  on_done=self.on_done)
        self.hand_cursor = False
        self.fade_t = None            # None = no fade, else seconds since Done was pressed
        self.Sprite_list.append(self.menu_book)

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        self.Sprite_list.update(dt)   # calls update(dt) on every sprite, incl. MenuBook
        self.money_hud.update(dt)
        if self.fade_t is not None:
            self.fade_t += dt
            if self.fade_t >= FADE_TIME:
                self.go_to_next_scene()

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
                                      orders=self.menu_book.ordered_items()))

    def on_order(self, name, price):
        """Called by the menu when a dish is clicked."""
        self.money_hud.spend(price, name)

    def on_draw(self):
        super().on_draw()
        self.Sprite_list.draw()
        self.menu_book.draw_overlay()  # open book + Open/Close buttons on top
        self.money_hud.draw()          # HUD last, so it is never dimmed
        if self.fade_t is not None:    # fade to black after Done
            a = int(255 * min(1.0, self.fade_t / FADE_TIME))
            arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, a))
        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):
        if self.fade_t is not None:    # ignore input while fading out
            return
        # TEMP: press M to simulate the waiter delivering the menu.
        # Later, call self.menu_book.deliver() when the waiter reaches the table.
        if key == arcade.key.M:
            self.menu_book.deliver()
        self.menu_book.on_key_press(key)

    def on_key_release(self, key, modifiers):
        return

    def _to_world(self, x, y):
        """Window pixels -> game-world coordinates (undoes the camera scale + black bars)."""
        p = self.camera.unproject((x, y))
        return p.x, p.y

    def on_mouse_motion(self, x, y, dx, dy):
        wx, wy = self._to_world(x, y)
        self.menu_book.on_mouse_motion(wx, wy)
        # hand cursor while pointing at a dish
        over_dish = self.menu_book.dish_at(wx, wy) is not None
        if over_dish != self.hand_cursor:
            self.hand_cursor = over_dish
            cursor = self.window.get_system_mouse_cursor(self.window.CURSOR_HAND) if over_dish else None
            self.window.set_mouse_cursor(cursor)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT and self.fade_t is None:
            self.menu_book.on_mouse_press(*self._to_world(x, y))

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.menu_book.on_mouse_release(*self._to_world(x, y))


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 2")
    window.show_view(Scene2(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()

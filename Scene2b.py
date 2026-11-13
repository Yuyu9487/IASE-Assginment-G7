"""
Scene2b - after ordering: waiting for the food, the customer plays on the iPad.

Flow (phases):
    enter      fade in from black (Scene2a faded out after "Done")
    character  plays CHARACTER_FRAMES (empty for now - plug your frames in later)
    slide      iPad rises from below the table (like out of a bag), lifts over the tabletop
    drop       lands on the table with a little bounce
    rest       short pause
    ipad       the Ipad class takes over: zoom in -> Cup Dodge -> back on the table (Objects/Ipad.py)
    done       hook for the next scene

The money from Scene2a is passed in and stays locked (shown as PAID).
"""
import arcade

import BaseView
from Objects.Ipad import Ipad
from Objects.Scene2.Layout import make_furniture, make_table, make_backdrop, draw_walls, seat_for, \
    MENU_ON_TABLE, TABLE_TOP_Y
from Objects.Scene2.Customer import Customer
from Objects.Scene2.Common import ease_in_out, lerp
from UIComponents.MoneyHUD import MoneyHUD

# ---------------------------------------------------------------- your character animation (later)
CHARACTER_FRAMES = []          # e.g. ["Assets/characters/protagonist/take_ipad_0.png", ...]
CHARACTER_POS = (285, 170)     # centre of the frames in the world (next to the chair)
CHARACTER_SIZE = (120, 180)    # w, h in world units
CHARACTER_FPS = 8

TIMES = {"enter": 0.6, "slide": 1.0, "drop": 0.45, "rest": 0.5}
# which phase comes after each timed phase ("enter" goes to "character" first if there are frames)
NEXT = {"enter": "slide", "slide": "drop", "drop": "rest", "rest": "ipad"}


# overshoot a little then settle (the bounce when the iPad lands)
def ease_out_back(t, s=1.7):
    t -= 1
    return 1 + (s + 1) * t ** 3 + s * t ** 2


class Scene2b(BaseView.BaseView):
    def __init__(self, backgroundColor, money=100, orders=None, people=1):
        super().__init__(backgroundColor)

        # ---- same room as Scene2a (no menu book: the waiter took it), Sam still in his seat
        self.backdrop = make_backdrop()
        self.furniture = make_furniture()
        self.table = make_table()
        self.sam = Customer(0)
        self.sam.sit_at(*seat_for(people))

        # ---- money from Scene2a, locked
        self.money_hud = MoneyHUD(right=self.WORLD_W - 12, top=self.WORLD_H - 10, start=money)
        self.money_hud.lock()

        # ---- character frames (optional)
        self.char_textures = [arcade.load_texture(p) for p in CHARACTER_FRAMES]
        self.character = arcade.Sprite(self.char_textures[0]) if self.char_textures else None
        self.char_list = arcade.SpriteList()
        if self.character:
            self.character.center_x, self.character.center_y = CHARACTER_POS
            self.character.width, self.character.height = CHARACTER_SIZE
            self.char_list.append(self.character)

        # ---- the iPad lies where the menu book was; hidden under the table until it slides out
        self.ipad = Ipad(MENU_ON_TABLE[0], TABLE_TOP_Y, orders=orders, on_finished=lambda: self._next("done"))
        self.ipad.place(self.ipad.rest_pos[0], -80, self.ipad.rest_scale, 0)
        self.ipad.alpha = 0
        self.ipad_behind_table = True

        self.phase = "enter"
        self.t = 0.0
        self.done_text = arcade.Text("Bon appetit!  (next scene goes here)", self.WORLD_W / 2, 440,
                                     arcade.color.WHITE, 16, anchor_x="center", anchor_y="center", bold=True)

    def _next(self, phase):
        self.phase, self.t = phase, 0.0
        if phase == "ipad":
            self.ipad.open()
        elif phase == "done":
            self.go_to_next_scene()

    # ------------------------------------------------------------ update
    def on_update(self, dt):
        self.t += dt
        self.money_hud.update(dt)
        self.ipad.update(dt)
        p, t = self.phase, self.t
        rx, ry = self.ipad.rest_pos
        s = self.ipad.rest_scale
        k = min(1.0, t / TIMES[p]) if p in TIMES else 0.0    # progress of a timed phase: 0 -> 1
        e = ease_in_out(k)                                    # same, but smooth start + stop

        if p == "character":
            i = int(t * CHARACTER_FPS)
            if i >= len(self.char_textures):
                self._next("slide")
            else:
                self.character.texture = self.char_textures[i]
                self.character.width, self.character.height = CHARACTER_SIZE

        elif p == "slide":     # rise from under the table, fading in, up past the tabletop
            self.ipad.place(rx - 30 + 30 * e, lerp(40, ry + 70, e), s, lerp(-10, 4, e))
            self.ipad.alpha = int(255 * min(1.0, 2 * k))     # fully visible halfway through
            self.ipad_behind_table = e < 0.75                 # comes out in front once it's above the top

        elif p == "drop":      # put it down on the table with a little bounce
            self.ipad.place(rx, lerp(ry + 70, ry, ease_out_back(k, 2.2)), s, lerp(4, 0, k))

        # every timed phase: when its time is up, go to the phase after it
        if p in NEXT and t >= TIMES[p]:
            self._next("character" if p == "enter" and self.character else NEXT[p])

    def go_to_next_scene(self):
        # TODO: switch to the next scene here, e.g.
        #   from Scene3 import Scene3
        #   self.window.show_view(Scene3(self.backgroundColor))
        pass

    # ------------------------------------------------------------ drawing
    def on_draw(self):
        super().on_draw()
        draw_walls()
        self.backdrop.draw()
        self.furniture.draw()
        self.sam.draw()
        behind = self.ipad_behind_table and self.phase in ("enter", "character", "slide")
        if behind:                     # still under the table: draw it before the table
            self.ipad.draw()
        self.table.draw()
        self.char_list.draw()
        if not behind:                 # on / above the table, or zoomed in
            self.ipad.draw()

        if self.ipad.dim < 0.5:        # money hidden while the iPad fills the screen
            self.money_hud.draw()
        if self.phase == "done":
            self.done_text.draw()
        if self.phase == "enter":      # fade in from black
            a = int(255 * (1 - min(1.0, self.t / TIMES["enter"])))
            arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, a))
        self.ui_manager.draw()

    # ------------------------------------------------------------ input: the iPad passes it to the game
    def on_key_press(self, key, modifiers):
        self.ipad.on_key_press(key)

    def on_key_release(self, key, modifiers):
        self.ipad.on_key_release(key)

    def on_mouse_motion(self, x, y, dx, dy):
        self.ipad.on_mouse_motion(*self.to_world(x, y))

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.ipad.on_mouse_press(*self.to_world(x, y))


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 2b")
    window.show_view(Scene2b(arcade.csscolor.CORNFLOWER_BLUE, money=54,
                             orders=[("Burger", 2, 25), ("Coffee", 1, 9)], people=1))
    arcade.run()

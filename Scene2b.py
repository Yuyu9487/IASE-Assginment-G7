"""
Scene2b - after ordering: waiting for the food, the customer plays on the iPad.

Flow (phases):
    enter      fade in from black (Scene2 faded out after "Done")
    character  plays CHARACTER_FRAMES (empty for now - plug your frames in later)
    slide      iPad rises from below the table (like out of a bag), lifts over and lands on the table
    rest       short pause
    zoom       iPad flies to the centre, grows to fill the window (with a margin) and straightens
    boot       iPad screen fades from your drawing into the game
    game       Cup Dodge (see Objects/Scene2/CupDodge.py)
    zoom_out   after winning: iPad goes back onto the table
    done       hook for the next scene

The money from Scene2 is passed in and stays locked (shown as PAID).
"""
import math

import arcade

import BaseView
from Objects.Scene2.Item import Chair, Table, Lamp, Candle
from Objects.Scene2.CupDodge import CupDodge
from UIComponents.MoneyHUD import MoneyHUD

# ---------------------------------------------------------------- your character animation (later)
CHARACTER_FRAMES = []          # e.g. ["Assets/characters/protagonist/take_ipad_0.png", ...]
CHARACTER_POS = (285, 170)     # centre of the frames in the world (next to the chair)
CHARACTER_SIZE = (120, 180)    # w, h in world units
CHARACTER_FPS = 8

# ---------------------------------------------------------------- iPad picture measurements
IPAD_IMAGE = "Assets/Scene2_Object/Ipad.png"          # 1152 x 859, your drawing (background removed)
IPAD_FRAME_IMAGE = "Assets/Scene2_Object/Ipad_frame.png"  # same picture with the screen cut out
IPAD_TILT = 22                 # the drawing is tilted 22 deg anticlockwise -> rotate 22 clockwise to level it
SCREEN_OFFSET = (20, -10)      # screen centre relative to the picture centre (pixels, y up)
SCREEN_SIZE = (635, 373)       # playable screen size in picture pixels, when level
FRAME_OFFSET_LEVEL = (-23.5, -2.5)   # white-frame centre relative to picture centre, when level
FRAME_SIZE_LEVEL = (827, 570)  # white-frame size in picture pixels, when level
ZOOM_MARGIN = 18               # world units left free around the iPad when zoomed in

# ---------------------------------------------------------------- iPad on the table
TABLE_TOP_Y = 178              # tabletop surface (same layout as Scene2)
IPAD_TABLE_X = 462            # between the lamp and the candle
IPAD_TABLE_WIDTH = 96          # iPad width while lying on the table (world units)

TIMES = {"enter": 0.6, "slide": 1.0, "drop": 0.45, "rest": 0.5, "zoom": 1.0, "boot": 0.7,
         "screen_off": 0.35, "zoom_out": 0.8}


def ease_in_out(t):
    return (1 - math.cos(math.pi * t)) / 2


def ease_out_back(t, s=1.7):
    t -= 1
    return 1 + (s + 1) * t ** 3 + s * t ** 2


def lerp(a, b, t):
    return a + (b - a) * t


class Scene2b(BaseView.BaseView):
    def __init__(self, backgroundColor, money=100, orders=None):
        super().__init__(backgroundColor)

        # ---- same furniture layout as Scene2 (no menu book: the waiter took it)
        self.furniture = arcade.SpriteList()
        self.furniture.append(Chair(285, 131, 143, 167))
        self.furniture.append(Table(450, 130, 200, 120))
        self.furniture.append(Lamp(385, 225, 62, 105))
        self.furniture.append(Candle(522, 195, 36, 40))

        # ---- money from Scene2, locked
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

        # ---- iPad sprites (full drawing + frame-only version on top of the game)
        self.ipad = arcade.Sprite(arcade.load_texture(IPAD_IMAGE))
        self.ipad_frame = arcade.Sprite(arcade.load_texture(IPAD_FRAME_IMAGE))
        self.ipad_list = arcade.SpriteList()
        self.ipad_list.append(self.ipad)
        self.frame_list = arcade.SpriteList()
        self.frame_list.append(self.ipad_frame)
        self.img_w = self.ipad.texture.width

        # where the iPad rests on the table, and where it ends up when zoomed in
        self.table_scale = IPAD_TABLE_WIDTH / self.img_w
        self.rest_pos = (IPAD_TABLE_X, TABLE_TOP_Y + self.ipad.texture.height * self.table_scale * 0.40)
        fw, fh = FRAME_SIZE_LEVEL
        self.zoom_scale = min((self.WORLD_W - 2 * ZOOM_MARGIN) / fw, (self.WORLD_H - 2 * ZOOM_MARGIN) / fh)
        s = self.zoom_scale
        self.zoom_pos = (self.WORLD_W / 2 - FRAME_OFFSET_LEVEL[0] * s,
                         self.WORLD_H / 2 - FRAME_OFFSET_LEVEL[1] * s)

        # ---- the game lives exactly on the (level) iPad screen
        sx, sy = self._rotate(SCREEN_OFFSET, IPAD_TILT)
        gcx, gcy = self.zoom_pos[0] + sx * s, self.zoom_pos[1] + sy * s
        gw, gh = SCREEN_SIZE[0] * s, SCREEN_SIZE[1] * s
        self.game = CupDodge((gcx - gw / 2, gcy - gh / 2, gw, gh), orders=orders,
                             on_continue=self.on_game_won)

        self.phase = "enter"
        self.t = 0.0
        self.dim = 0.0          # dark overlay behind the zoomed iPad (0..1)
        self.boot = 0.0         # 0 = your iPad drawing, 1 = game fully on
        self.ipad_behind_table = True
        self._place_ipad(self.rest_pos[0], -80, self.table_scale, 0)
        self.ipad.alpha = 0
        self.done_text = arcade.Text("Bon appetit!  (next scene goes here)", self.WORLD_W / 2, 440,
                                     arcade.color.WHITE, 16, anchor_x="center", anchor_y="center", bold=True)

    # ------------------------------------------------------------ helpers
    @staticmethod
    def _rotate(offset, clockwise_deg):
        """Rotate a (x, y-up) offset clockwise, the same way arcade rotates sprites."""
        a = math.radians(clockwise_deg)
        x, y = offset
        return x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)

    def _place_ipad(self, x, y, scale, angle):
        for spr in (self.ipad, self.ipad_frame):
            spr.center_x, spr.center_y = x, y
            spr.scale = scale
            spr.angle = angle

    def _next(self, phase):
        self.phase, self.t = phase, 0.0

    # ------------------------------------------------------------ update
    def on_update(self, dt):
        self.t += dt
        self.money_hud.update(dt)
        p, t = self.phase, self.t
        rx, ry = self.rest_pos

        if p == "enter":
            if t >= TIMES["enter"]:
                self._next("character" if self.character else "slide")

        elif p == "character":
            i = int(t * CHARACTER_FPS)
            if i >= len(self.char_textures):
                self._next("slide")
            else:
                self.character.texture = self.char_textures[i]
                self.character.width, self.character.height = CHARACTER_SIZE

        elif p == "slide":     # rise from under the table, fading in, up past the tabletop
            k = ease_in_out(min(1.0, t / TIMES["slide"]))
            self._place_ipad(rx - 30 + 30 * k, lerp(40, ry + 70, k), self.table_scale, lerp(-10, 4, k))
            self.ipad.alpha = int(255 * min(1.0, t / (TIMES["slide"] * 0.5)))
            self.ipad_behind_table = k < 0.75          # comes out in front once it's above the top
            if t >= TIMES["slide"]:
                self._next("drop")

        elif p == "drop":      # put it down on the table with a little bounce
            k = min(1.0, t / TIMES["drop"])
            self._place_ipad(rx, lerp(ry + 70, ry, ease_out_back(k, 2.2)), self.table_scale, lerp(4, 0, k))
            if t >= TIMES["drop"]:
                self._next("rest")

        elif p == "rest":
            if t >= TIMES["rest"]:
                self._next("zoom")

        elif p == "zoom":
            k = ease_in_out(min(1.0, t / TIMES["zoom"]))
            zx, zy = self.zoom_pos
            self._place_ipad(lerp(rx, zx, k), lerp(ry, zy, k), lerp(self.table_scale, self.zoom_scale, k),
                             IPAD_TILT * k)
            self.dim = k
            if t >= TIMES["zoom"]:
                self._next("boot")

        elif p == "boot":
            self.boot = min(1.0, t / TIMES["boot"])
            self.game.update(dt)
            if t >= TIMES["boot"]:
                self._next("game")

        elif p == "game":
            self.game.update(dt)

        elif p == "screen_off":   # game fades back into your iPad drawing before it shrinks
            self.boot = 1 - min(1.0, t / TIMES["screen_off"])
            if t >= TIMES["screen_off"]:
                self.boot = 0.0
                self._next("zoom_out")

        elif p == "zoom_out":
            k = ease_in_out(min(1.0, t / TIMES["zoom_out"]))
            zx, zy = self.zoom_pos
            self._place_ipad(lerp(zx, rx, k), lerp(zy, ry, k), lerp(self.zoom_scale, self.table_scale, k),
                             IPAD_TILT * (1 - k))
            self.dim = 1 - k
            if t >= TIMES["zoom_out"]:
                self._next("done")
                self.go_to_next_scene()

    def on_game_won(self):
        """'Continue' on the win screen: put the iPad back on the table."""
        if self.phase == "game":
            self._next("screen_off")

    def go_to_next_scene(self):
        # TODO: switch to the next scene here, e.g.
        #   from Scene3 import Scene3
        #   self.window.show_view(Scene3(self.backgroundColor))
        pass

    # ------------------------------------------------------------ drawing
    def on_draw(self):
        super().on_draw()
        W, H = self.WORLD_W, self.WORLD_H
        zoomed = self.phase in ("zoom", "boot", "game", "screen_off", "zoom_out")

        if self.ipad_behind_table and self.phase in ("slide", "enter", "character"):
            self.ipad_list.draw()
            self.furniture.draw()
            self.char_list.draw()
        else:
            self.furniture.draw()
            self.char_list.draw()
            if self.dim > 0:
                arcade.draw_lrbt_rectangle_filled(0, W, 0, H, (5, 8, 18, int(215 * self.dim)))
            if zoomed and self.boot > 0:
                # game underneath, frame-only iPad on top hides anything outside the screen
                self.game.draw()
                if self.boot < 1:      # screen "turning on": black fading away
                    l, b, w, h = self.game.l, self.game.b, self.game.w, self.game.h
                    arcade.draw_lrbt_rectangle_filled(l - 40, l + w + 40, b - 30, b + h + 30,
                                                      (0, 0, 0, int(255 * (1 - self.boot))))
                self.ipad.alpha = int(255 * (1 - self.boot))
                self.ipad_frame.alpha = 255
                self.frame_list.draw()
                if self.ipad.alpha > 0:
                    self.ipad_list.draw()
            else:
                self.ipad.alpha = 255 if self.phase != "slide" else self.ipad.alpha
                self.ipad_list.draw()

        if not zoomed or self.dim < 0.5:
            self.money_hud.draw()
        if self.phase == "done":
            self.done_text.draw()
        if self.phase == "enter":   # fade in from black
            a = int(255 * (1 - min(1.0, self.t / TIMES["enter"])))
            arcade.draw_lrbt_rectangle_filled(0, W, 0, H, (0, 0, 0, a))
        self.ui_manager.draw()

    # ------------------------------------------------------------ input
    def _to_world(self, x, y):
        p = self.camera.unproject((x, y))
        return p.x, p.y

    def on_key_press(self, key, modifiers):
        if self.phase == "game":
            self.game.on_key_press(key)

    def on_key_release(self, key, modifiers):
        self.game.on_key_release(key)

    def on_mouse_motion(self, x, y, dx, dy):
        if self.phase == "game":
            self.game.on_mouse_motion(*self._to_world(x, y))

    def on_mouse_press(self, x, y, button, modifiers):
        if self.phase == "game" and button == arcade.MOUSE_BUTTON_LEFT:
            self.game.on_mouse_press(*self._to_world(x, y))


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 2b")
    window.show_view(Scene2b(arcade.csscolor.CORNFLOWER_BLUE, money=54,
                             orders=[("Burger", 2, 25), ("Coffee", 1, 9)]))
    arcade.run()

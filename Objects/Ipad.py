"""
Ipad - the iPad with the Cup Dodge game on its screen. Any scene can use it (Scene2b, Scene3, ...).

How a scene uses it:

    self.ipad = Ipad(x=398, surface_y=200, orders=orders, on_finished=self.go_to_next_scene)

    # bring it in YOUR way (optional): move / turn / fade it while it is "idle"
    self.ipad.place(x, y, scale, angle)     # scale 1 = full picture size
    self.ipad.alpha = 128                   # 0 = invisible, 255 = solid
    # ...then put it back where it lies and start:
    self.ipad.open()                        # zoom in -> screen turns on -> Cup Dodge

    on_update:        self.ipad.update(dt)
    on_draw:          self.ipad.draw()      # draw it AFTER the room: it dims everything behind it
    on_key_press:     self.ipad.on_key_press(key)
    on_key_release:   self.ipad.on_key_release(key)
    on_mouse_motion:  self.ipad.on_mouse_motion(*self.to_world(x, y))
    on_mouse_press:   self.ipad.on_mouse_press(*self.to_world(x, y))

When the game is won (Continue, or Skip / TAB): screen off -> shrinks back to where it was lying
-> on_finished() is called. The scene decides what comes next.

Phases: idle -> zoom -> boot -> game -> screen_off -> zoom_out -> done
"""
import math

import arcade

from BaseView import BaseView
from Objects.Scene2.CupDodge import CupDodge
from Objects.Scene2.Common import ease_in_out, lerp

# your iPad drawing (1152 x 859, background removed)
IPAD = arcade.load_texture("Assets/Scene2_Object/Ipad.png")
# the same drawing with the screen cut out: laid over the game so nothing shows outside the screen
IPAD_FRAME = arcade.load_texture("Assets/Scene2_Object/Ipad_frame.png")

# ---- measurements of the drawing
TILT = 22                      # the drawing is tilted 22 deg anticlockwise -> rotate 22 clockwise to level it
SCREEN_OFFSET = (20, -10)      # screen centre relative to the picture centre (pixels, y up)
SCREEN_SIZE = (635, 373)       # playable screen size in picture pixels, when level
FRAME_OFFSET = (-23.5, -2.5)   # white-frame centre relative to picture centre, when level
FRAME_SIZE = (827, 570)        # white-frame size in picture pixels, when level

ZOOM_MARGIN = 18               # world units left free around the iPad when zoomed in
WIDTH_ON_TABLE = 96            # iPad width while lying on a table (world units)

TIMES = {"zoom": 1.0, "boot": 0.7, "screen_off": 0.35, "zoom_out": 0.8}
NEXT = {"zoom": "boot", "boot": "game", "screen_off": "zoom_out", "zoom_out": "done"}


# turn an (x, y-up) offset clockwise, the same way arcade turns sprites
def _rotate(offset, clockwise_deg):
    a = math.radians(clockwise_deg)
    x, y = offset
    return x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)


class Ipad:
    def __init__(self, x, surface_y, orders=None, on_finished=None, width=WIDTH_ON_TABLE):
        """
        x, surface_y: where it lies (centre x, and the height of the table top it lies on)
        orders:       [(name, count, price), ...] shown on the game's win screen
        on_finished:  function called once the game is over and the iPad is back on the table
        """
        self.on_finished = on_finished
        self.ipad, self.frame = arcade.Sprite(IPAD), arcade.Sprite(IPAD_FRAME)
        self.ipad_list, self.frame_list = arcade.SpriteList(), arcade.SpriteList()
        self.ipad_list.append(self.ipad)
        self.frame_list.append(self.frame)

        # lying on the table
        self.rest_scale = width / IPAD.width
        self.rest_pos = (x, surface_y + IPAD.height * self.rest_scale * 0.40)
        # zoomed in: level, as big as the world allows (with a margin)
        W, H = BaseView.WORLD_W, BaseView.WORLD_H
        s = self.zoom_scale = min((W - 2 * ZOOM_MARGIN) / FRAME_SIZE[0], (H - 2 * ZOOM_MARGIN) / FRAME_SIZE[1])
        self.zoom_pos = (W / 2 - FRAME_OFFSET[0] * s, H / 2 - FRAME_OFFSET[1] * s)

        # Cup Dodge lives exactly on the (level) zoomed-in screen
        sx, sy = _rotate(SCREEN_OFFSET, TILT)
        gw, gh = SCREEN_SIZE[0] * s, SCREEN_SIZE[1] * s
        gx, gy = self.zoom_pos[0] + sx * s - gw / 2, self.zoom_pos[1] + sy * s - gh / 2
        self.game = CupDodge((gx, gy, gw, gh), orders=orders, on_continue=self.close)

        self.phase, self.t = "idle", 0.0
        self.dim = 0.0                     # dark overlay behind the zoomed iPad (0..1)
        self.boot = 0.0                    # 0 = your iPad drawing, 1 = game fully on
        self.place(*self.rest_pos, self.rest_scale, 0)

    # ------------------------------------------------------------ for the scene
    # move / size / turn the iPad (use it for your own entrance animation while it is "idle")
    def place(self, x, y, scale, angle):
        for spr in (self.ipad, self.frame):
            spr.center_x, spr.center_y = x, y
            spr.scale = scale
            spr.angle = angle

    # see-through-ness of the iPad picture: 0 = invisible, 255 = solid
    @property
    def alpha(self):
        return self.ipad.alpha

    @alpha.setter
    def alpha(self, value):
        self.ipad.alpha = value

    # start: zoom in from where it lies -> screen on -> game
    def open(self):
        if self.phase == "idle":
            self.place(*self.rest_pos, self.rest_scale, 0)
            self._next("zoom")

    # game won (Continue / Skip): screen off -> back to the table -> on_finished()
    def close(self):
        if self.phase == "game":
            self._next("screen_off")

    def _next(self, phase):
        self.phase, self.t = phase, 0.0
        if phase == "done" and self.on_finished:
            self.on_finished()

    # ------------------------------------------------------------ per frame
    def update(self, dt):
        p = self.phase
        if p in ("idle", "done"):
            return
        self.t += dt
        k = min(1.0, self.t / TIMES[p]) if p in TIMES else 0.0    # progress of a timed phase: 0 -> 1
        e = ease_in_out(k)                                         # same, smooth start + stop
        (rx, ry), (zx, zy) = self.rest_pos, self.zoom_pos

        if p == "zoom":            # fly to the centre, grow, level out, dim the room
            self.place(lerp(rx, zx, e), lerp(ry, zy, e), lerp(self.rest_scale, self.zoom_scale, e), TILT * e)
            self.dim = e
        elif p == "boot":          # your drawing fades into the game
            self.boot = k
        elif p == "screen_off":    # game fades back into your drawing
            self.boot = 1 - k
        elif p == "zoom_out":      # back onto the table
            self.place(lerp(zx, rx, e), lerp(zy, ry, e), lerp(self.zoom_scale, self.rest_scale, e), TILT * (1 - e))
            self.dim = 1 - e

        if p in ("boot", "game"):
            self.game.update(dt)
        if p in NEXT and self.t >= TIMES[p]:
            self._next(NEXT[p])

    def draw(self):
        W, H = BaseView.WORLD_W, BaseView.WORLD_H
        if self.dim > 0:
            arcade.draw_lrbt_rectangle_filled(0, W, 0, H, (5, 8, 18, int(215 * self.dim)))
        if self.boot <= 0:
            self.ipad_list.draw()
            return
        # game underneath, frame-only iPad on top hides anything outside the screen
        self.game.draw()
        if self.boot < 1:          # screen "turning on / off": black + your drawing fading
            g = self.game
            arcade.draw_lrbt_rectangle_filled(g.l - 40, g.r + 40, g.b - 30, g.t + 30,
                                              (0, 0, 0, int(255 * (1 - self.boot))))
        self.frame_list.draw()
        if self.boot < 1:
            self.ipad.alpha = int(255 * (1 - self.boot))
            self.ipad_list.draw()
            self.ipad.alpha = 255

    # ------------------------------------------------------------ input (only while the game is on)
    def on_key_press(self, key):
        if self.phase == "game":
            self.game.on_key_press(key)

    def on_key_release(self, key):
        self.game.on_key_release(key)

    def on_mouse_motion(self, x, y):
        if self.phase == "game":
            self.game.on_mouse_motion(x, y)

    def on_mouse_press(self, x, y):
        if self.phase == "game":
            self.game.on_mouse_press(x, y)

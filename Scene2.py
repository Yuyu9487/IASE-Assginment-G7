"""
Scene2 - walking into the bistro in 1st person (you see through Sam's eyes).

    W / S   walk forward / back        A / D   step left / right
    The waiter comes to meet you and asks "how many people?" -> answer 1 / 2 / 3+
    (click or press 1 / 2 / 3), then walk to the glowing table -> fade -> Scene2a (seated).

Fake 3D, no real 3D engine: every thing has a room position
    x = left / right,  y = height above the floor,  z = depth (0 = door, ROOM_Z = back wall)
and project() turns it into a screen point. The further away (z - cam_z), the smaller it is
and the closer to the horizon. Things are drawn far -> near so near things cover far ones.
"""
import math

import arcade
import BaseView
from Objects.Scene2.Layout import CHAIR, TABLE, LAMP, CANDLE, CEILING_LIGHT, WALL, FLOOR
from Objects.Scene2.ChatBubble import ChatBubble, FONT
from Objects.Scene2.Common import load_pic, draw_hint, ease_in_out
from SoundManager import SoundManager

# the waiter picture (placeholder until the real waiter is drawn)
WAITER = load_pic("Assets/characters/waiter/waiterPlaceHolder.png")

# ---- room (world units ~ cm)
ROOM_X, ROOM_Z, CEILING = 450, 1400, 320     # half width, depth, ceiling height
EYE = 165                  # Sam's eye height
FOCAL = 500                # how "zoomed in" the view is
HORIZON = 260              # screen y of eye level
NEAR = 30                  # things closer than this are not drawn
SPEED = 280                # walking speed
TABLE_H, TABLE_TOP = 85, 62                  # table height, height of its top surface

# ---- story
WAITER_START, WAITER_POS, WAITER_H = 1150, (0, 470), 178   # waiter walks from z=1150 to WAITER_POS
WAITER_WALK_TIME = 2.5
TALK_DIST = 330            # the waiter starts talking when you are this close (in depth)
MEET_DIST = 300            # how close you can get to her before she has greeted you
GOAL = (260, 1000)         # Sam's table for 1 / 2 / 3+ (same table for now)
SIT_DIST = 200             # this close to the glowing table -> sit down
BUBBLE_HOLD = 1.1          # seconds a bubble stays after it is fully typed
FADE_TIME = 0.7
SAM_REPLIES = {1: "Just me, thanks.", 2: "Two of us, please.", 3: "Three or more of us!"}


# one table set: chair on the left, table, lamp + candle on its top (x, y, z, picture, height)
def table_set(x, z):
    return [(x - 60, 0, z + 2, CHAIR, 100), (x + 10, 0, z, TABLE, TABLE_H),
            (x + 30, TABLE_TOP, z - 1, LAMP, 55), (x - 5, TABLE_TOP, z - 2, CANDLE, 14)]


SETS = [(-300, 620), (330, 560), (-290, 1080), GOAL, (-20, 1320)]
LIGHTS = [(-200, 500), (200, 500), (-200, 1000), (200, 1000), (0, 1300)]
ROOM = sum((table_set(x, z) for x, z in SETS), []) + \
       [(x, CEILING - 80, z, CEILING_LIGHT, 80) for x, z in LIGHTS]


class Scene2(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        self.cx, self.cz = 0.0, 0.0          # where Sam stands (the camera)
        self.vx = self.vz = 0.0              # smooth walking speed
        self.eye = EYE
        self.step_t = 0.0                    # for the head bob
        self.keys = set()
        self.t = 0.0
        self.phase = "walk"                  # walk -> greet -> answer -> reply -> lead -> to_table -> sit
        self.people = 1
        self.bubble = None
        self.bubble_hold = 0.0
        self.fade_t = None
        self.hint = arcade.Text("W  A  S  D  to walk", 34, 30, (255, 241, 214), 13,
                                font_name=FONT, anchor_y="center", bold=True)

    # ------------------------------------------------------------ fake 3D
    def project(self, x, y, z):
        """Room point -> (screen x, screen y, size factor). Far = small + near the horizon."""
        k = FOCAL / (z - self.cz)
        return 450 + (x - self.cx) * k, HORIZON + (y - self.eye) * k, k

    def waiter_z(self):
        return WAITER_START + (WAITER_POS[1] - WAITER_START) * ease_in_out(min(1.0, self.t / WAITER_WALK_TIME))

    # ------------------------------------------------------------ speech (same as before, now in 1st person)
    def say(self, who, text, choices=None):
        if who == "waiter":                  # bubble above the waiter's head
            x, y, _ = self.project(WAITER_POS[0], WAITER_H + 8, self.waiter_z())
            x, sound = max(130, min(770, x)), SoundManager.waiter         # keep the bubble on screen
        else:                                # Sam is "you": his bubble comes from the bottom of the screen
            x, y, sound = 450, 110, SoundManager.sam
        self.bubble = ChatBubble(text, x, y, name=who.capitalize(), choices=choices, sound=sound)
        self.bubble_hold = 0.0

    def bubble_finished(self):
        return self.bubble is not None and self.bubble.done and self.bubble_hold >= BUBBLE_HOLD

    def answer(self, people):
        self.people = people
        self.phase = "reply"
        self.say("sam", SAM_REPLIES[people])

    def skip_bubble(self):
        """Space / click: finish the typing, or move on to the next line."""
        if not self.bubble.done:
            self.bubble.skip()
        elif not self.bubble.choices:
            self.bubble_hold = BUBBLE_HOLD

    # ------------------------------------------------------------ update
    def on_update(self, dt):
        self.t += dt
        if self.bubble:
            self.bubble.update(dt)
            if self.bubble.done and not self.bubble.choices:
                self.bubble_hold += dt
        self.walk(dt)

        if self.phase == "walk" and self.waiter_z() - self.cz < TALK_DIST and self.t > WAITER_WALK_TIME:
            self.phase = "greet"
            self.say("waiter", "Welcome to Gourmet Bar! How many people?")
        elif self.phase == "greet" and self.bubble_finished():
            self.phase = "answer"
            self.say("sam", "A table for...", choices=["1", "2", "3+"])
        elif self.phase == "reply" and self.bubble_finished():
            self.phase = "lead"
            self.say("waiter", "Right this way! Your table is the one with the warm glow.")
        elif self.phase == "lead" and self.bubble_finished():
            self.phase, self.bubble = "to_table", None
            self.hint.text = "Walk to the glowing table"
        elif self.phase == "to_table" and math.hypot(self.cx - GOAL[0], self.cz - GOAL[1]) < SIT_DIST:
            self.phase, self.fade_t = "sit", 0.0

        if self.fade_t is not None:
            self.fade_t += dt
            if self.fade_t >= FADE_TIME:
                from Scene2a import Scene2a
                self.window.show_view(Scene2a(self.backgroundColor, people=self.people))

    def walk(self, dt):
        """WASD with smooth start / stop, a small head bob, and no walking through furniture."""
        free = self.phase in ("walk", "to_table")
        k = self.keys
        ix = ((arcade.key.D in k) - (arcade.key.A in k)) * free
        iz = ((arcade.key.W in k) - (arcade.key.S in k)) * free
        n = math.hypot(ix, iz) or 1
        self.vx += (ix / n * SPEED - self.vx) * min(1.0, dt * 8)
        self.vz += (iz / n * SPEED - self.vz) * min(1.0, dt * 8)
        nx = max(-ROOM_X + 60, min(ROOM_X - 60, self.cx + self.vx * dt))
        nz = max(0.0, min(ROOM_Z - 150, self.cz + self.vz * dt))
        if self.phase == "walk":             # can't walk past the waiter before she greets you
            nz = min(nz, self.waiter_z() - MEET_DIST)
        blockers = SETS + [(WAITER_POS[0], self.waiter_z())]
        if not any(abs(nx - bx) < 110 and abs(nz - bz) < 80 for bx, bz in blockers):
            self.cx, self.cz = nx, nz
        moving = min(1.0, math.hypot(self.vx, self.vz) / SPEED)
        self.step_t += dt * 9 * moving
        self.eye = EYE + math.sin(self.step_t) * 3 * moving

    # ------------------------------------------------------------ drawing
    def on_draw(self):
        super().on_draw()
        self.draw_room()
        if self.phase in ("to_table", "sit"):             # warm glow on the floor under Sam's table
            gx, gy, k = self.project(GOAL[0], 0, GOAL[1])
            a = int(90 + 60 * math.sin(self.t * 3))
            arcade.draw_ellipse_filled(gx, gy, 300 * k, 70 * k, (255, 210, 120, a))

        things = ROOM + [(WAITER_POS[0], 0, self.waiter_z(), WAITER, WAITER_H)]
        for x, y, z, tex, h in sorted(things, key=lambda th: -th[2]):     # far -> near
            d = z - self.cz
            if d < NEAR:
                continue
            sx, sy, k = self.project(x, y, z)
            w = h * tex.width / tex.height
            shade = int(255 * max(0.6, 1 - d / 3000))   # far things a little darker
            arcade.draw_texture_rect(tex, arcade.LBWH(sx - w * k / 2, sy, w * k, h * k),
                                     color=arcade.types.Color(shade, shade, shade))

        if self.bubble:
            self.bubble.draw()
        if self.phase in ("walk", "to_table"):
            draw_hint(self.hint, self.t)
        fade = max(1 - self.t / FADE_TIME, 0 if self.fade_t is None else min(1.0, self.fade_t / FADE_TIME))
        if fade > 0:
            arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, int(255 * fade)))

    def draw_room(self):
        """Side walls (background), ceiling, wooden floor with boards, back wall."""
        side = tuple(int(c * 0.75) for c in WALL)
        arcade.draw_lrbt_rectangle_filled(0, 900, 0, 500, side)
        near = self.cz + NEAR

        def flat(y, colour):                 # floor or ceiling: 4 corners from near to the back wall
            pts = [self.project(x, y, z)[:2] for x, z in
                   ((-ROOM_X, near), (ROOM_X, near), (ROOM_X, ROOM_Z), (-ROOM_X, ROOM_Z))]
            arcade.draw_polygon_filled(pts, colour)

        flat(CEILING, (30, 24, 20))
        flat(0, FLOOR)
        board = tuple(int(c * 0.8) for c in FLOOR)
        for z in range(int(near // 100 + 1) * 100, ROOM_Z, 100):              # boards across
            (x1, y1, _), (x2, y2, _) = self.project(-ROOM_X, 0, z), self.project(ROOM_X, 0, z)
            arcade.draw_line(x1, y1, x2, y2, board, 2)
        for x in range(-ROOM_X, ROOM_X + 1, 90):                              # boards along
            (x1, y1, _), (x2, y2, _) = self.project(x, 0, near), self.project(x, 0, ROOM_Z)
            arcade.draw_line(x1, y1, x2, y2, board, 2)
        l, b, _ = self.project(-ROOM_X, 0, ROOM_Z)
        r, t, _ = self.project(ROOM_X, CEILING, ROOM_Z)
        arcade.draw_lrbt_rectangle_filled(l, r, b, t, WALL)

    # ------------------------------------------------------------ input
    def on_key_press(self, key, modifiers):
        self.keys.add(key)
        if self.phase == "answer" and self.bubble.done and key in (arcade.key.KEY_1, arcade.key.KEY_2, arcade.key.KEY_3):
            self.answer({arcade.key.KEY_1: 1, arcade.key.KEY_2: 2, arcade.key.KEY_3: 3}[key])
        elif key == arcade.key.SPACE and self.bubble:
            self.skip_bubble()

    def on_key_release(self, key, modifiers):
        self.keys.discard(key)

    def on_mouse_motion(self, x, y, dx, dy):
        if self.bubble:
            self.bubble.on_mouse_motion(*self.to_world(x, y))

    def on_mouse_press(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT or not self.bubble:
            return
        i = self.bubble.choice_at(*self.to_world(x, y)) if self.phase == "answer" else None
        if i is not None:
            self.answer(i + 1)
        else:
            self.skip_bubble()


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 2")
    window.show_view(Scene2(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()

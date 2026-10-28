"""
CupDodge - the mini-game on the iPad while waiting for the food.

Move the cup with the arrow keys / WASD and survive until the food arrives.
Dangers:
    LASER    - a red dashed warning line flashes, then a beam fires across the screen
    BOMB     - a red circle shows the blast area while the fuse burns, then it explodes
    CUTLERY  - forks and knives fly in from the sides
Bonus:
    HEART    - appears now and then when you have lost a life, pick it up for +1

4 lives: filled red hearts; a heart you lose turns into a hollow red outline.

Everything is drawn in WORLD coordinates inside `area` = (left, bottom, width, height),
so the scene can put the game anywhere (here: inside the iPad screen).
"""
import math
import random

import arcade

CUP_IMAGE = "Assets/Scene2_Object/Cup.png"

FOOD_TIME = 45.0         # seconds to survive until the food arrives
MAX_LIVES = 4
CUP_HEIGHT = 50          # cup size on screen (world units)
CUP_RADIUS = 13          # hit circle - a bit smaller than the picture, so it feels fair
SPEED = 240              # cup speed (world units / second)
INVULNERABLE = 1.4       # seconds of blinking after a hit

RED = (235, 55, 75)
CYAN = (90, 225, 255)
GOLD = (240, 200, 90)
WHITE = (240, 240, 250)
BG_TOP = (14, 18, 38)
BG_BOTTOM = (28, 16, 44)


# ---------------------------------------------------------------- small helpers
def _heart_points(cx, cy, size):
    """Classic heart curve, `size` = roughly half the width."""
    pts = []
    for i in range(40):
        t = 2 * math.pi * i / 40
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * size / 16, cy + y * size / 16))
    return pts


def draw_heart(cx, cy, size, filled, alpha=255):
    pts = _heart_points(cx, cy, size)
    if filled:
        arcade.draw_polygon_filled(pts, (*RED, alpha))
        arcade.draw_polygon_outline(pts, (140, 20, 35, alpha), 2)
        # little shine
        arcade.draw_circle_filled(cx - size * 0.45, cy + size * 0.35, size * 0.18, (255, 200, 210, alpha))
    else:
        arcade.draw_polygon_outline(pts, (*RED, alpha), 2)


def _rot(points, ang, cx, cy):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in points]


def _seg_dist(px, py, ax, ay, bx, by):
    abx, aby = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * abx + (py - ay) * aby) / max(1e-6, abx * abx + aby * aby)))
    return math.hypot(px - (ax + abx * t), py - (ay + aby * t))


class GameButton:
    def __init__(self, text, x, y, w=150, h=40):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.hover = False
        self.label = arcade.Text(text, x, y, (20, 25, 40), 16, anchor_x="center",
                                 anchor_y="center", bold=True)

    def contains(self, px, py):
        return abs(px - self.x) <= self.w / 2 and abs(py - self.y) <= self.h / 2

    def draw(self):
        l, r, b, t = self.x - self.w / 2, self.x + self.w / 2, self.y - self.h / 2, self.y + self.h / 2
        arcade.draw_lrbt_rectangle_filled(l, r, b, t, (130, 240, 255) if self.hover else CYAN)
        arcade.draw_lrbt_rectangle_outline(l, r, b, t, WHITE, 2)
        self.label.draw()


# ---------------------------------------------------------------- the game
class CupDodge:
    def __init__(self, area, orders=None, on_continue=None):
        """
        area:        (left, bottom, width, height) of the playfield in world units
        orders:      [(name, count, price), ...] shown on the win screen
        on_continue: function called when "Continue" is clicked after winning
        """
        self.l, self.b, self.w, self.h = area
        self.r, self.t = self.l + self.w, self.b + self.h
        self.cx, self.cy = self.l + self.w / 2, self.b + self.h / 2
        self.orders = orders or []
        self.on_continue = on_continue

        self.cup = arcade.Sprite(arcade.load_texture(CUP_IMAGE))
        self.cup.scale = CUP_HEIGHT / self.cup.texture.height
        self.cup_list = arcade.SpriteList()
        self.cup_list.append(self.cup)

        self.keys = set()
        self.clock = 0.0                 # always running (for animations)
        self.state = "title"             # title -> play -> win / lose
        self.stars = [(random.uniform(self.l, self.r), random.uniform(self.b, self.t),
                       random.uniform(0, 6.28)) for _ in range(40)]

        # text objects (created once, re-used every frame)
        cx, t = self.cx, self.t
        self.txt_title = arcade.Text("CUP DODGE", cx, self.cy + 88, CYAN, 34, anchor_x="center",
                                     anchor_y="center", bold=True)
        self.txt_sub = arcade.Text("Dodge lasers, bombs & flying cutlery", cx, self.cy + 56, WHITE, 12,
                                   anchor_x="center", anchor_y="center")
        self.txt_ctrl = arcade.Text("Move: arrow keys / WASD", cx, self.cy - 52, (180, 190, 220), 11,
                                    anchor_x="center", anchor_y="center")
        self.txt_start = arcade.Text("Press SPACE or click to start", cx, self.cy - 76, GOLD, 13,
                                     anchor_x="center", anchor_y="center", bold=True)
        self.txt_timer = arcade.Text("", cx, t - 16, WHITE, 12, anchor_x="center", anchor_y="center",
                                     bold=True)
        self.txt_big = arcade.Text("", cx, self.cy + 52, WHITE, 24, anchor_x="center", anchor_y="center",
                                   bold=True)
        self.txt_info = arcade.Text("", cx, self.cy + 2, WHITE, 12, anchor_x="center", anchor_y="center",
                                    multiline=True, width=int(self.w - 60), align="center")
        self.txt_float = []              # "+1" popups: [Text, age]
        self.button = GameButton("Retry", cx, self.cy - 52)
        self.reset()

    # ------------------------------------------------------------ setup
    def reset(self):
        self.px, self.py = self.cx, self.cy
        self.vx = self.vy = 0.0
        self.lives = MAX_LIVES
        self.heart_anim = [None] * MAX_LIVES      # seconds since that heart was lost / gained
        self.elapsed = 0.0
        self.invuln = 0.0
        self.shake = 0.0
        self.flash = 0.0
        self.lasers, self.bombs, self.cutlery, self.pickups, self.parts = [], [], [], [], []
        self.next_laser, self.next_bomb, self.next_cut, self.next_heart = 1.5, 3.0, 5.0, 12.0

    def start(self):
        self.reset()
        self.state = "play"

    # ------------------------------------------------------------ input
    def on_key_press(self, key):
        self.keys.add(key)
        if self.state == "title" and key in (arcade.key.SPACE, arcade.key.ENTER):
            self.start()
        elif self.state == "lose" and key in (arcade.key.R, arcade.key.SPACE, arcade.key.ENTER):
            self.start()
        elif self.state == "win" and key in (arcade.key.SPACE, arcade.key.ENTER) and self.on_continue:
            self.on_continue()

    def on_key_release(self, key):
        self.keys.discard(key)

    def on_mouse_motion(self, x, y):
        self.button.hover = self.button.contains(x, y)

    def on_mouse_press(self, x, y):
        if self.state == "title":
            self.start()
        elif self.state == "lose" and self.button.contains(x, y):
            self.start()
        elif self.state == "win" and self.button.contains(x, y) and self.on_continue:
            self.on_continue()

    # ------------------------------------------------------------ update
    def difficulty(self):
        return min(1.0, self.elapsed / FOOD_TIME)            # 0 -> 1 over the round

    def update(self, dt):
        self.clock += dt
        self._update_parts(dt)
        if self.state != "play":
            return

        self.elapsed += dt
        if self.elapsed >= FOOD_TIME:
            self._win()
            return
        d = self.difficulty()

        # ---- move the cup (smooth acceleration)
        k = self.keys
        ix = (arcade.key.RIGHT in k or arcade.key.D in k) - (arcade.key.LEFT in k or arcade.key.A in k)
        iy = (arcade.key.UP in k or arcade.key.W in k) - (arcade.key.DOWN in k or arcade.key.S in k)
        n = math.hypot(ix, iy) or 1
        self.vx += (ix / n * SPEED - self.vx) * min(1.0, dt * 12)
        self.vy += (iy / n * SPEED - self.vy) * min(1.0, dt * 12)
        hw, hh = self.cup.width / 2 * 0.8, self.cup.height / 2 * 0.9
        self.px = min(self.r - hw, max(self.l + hw, self.px + self.vx * dt))
        self.py = min(self.t - 36 - hh, max(self.b + hh, self.py + self.vy * dt))   # keep clear of the HUD row

        # ---- spawn dangers (more often as time goes on)
        self.next_laser -= dt
        self.next_bomb -= dt
        self.next_cut -= dt
        self.next_heart -= dt
        if self.next_laser <= 0:
            self._spawn_laser(d)
            self.next_laser = random.uniform(2.4, 3.0) - 1.3 * d
        if self.next_bomb <= 0:
            self._spawn_bomb(d)
            self.next_bomb = random.uniform(2.8, 3.6) - 1.5 * d
        if self.next_cut <= 0:
            self._spawn_cutlery(d)
            self.next_cut = random.uniform(1.4, 2.0) - 1.0 * d
        if self.next_heart <= 0:
            if self.lives < MAX_LIVES:
                self.pickups.append({"x": random.uniform(self.l + 40, self.r - 40),
                                     "y": random.uniform(self.b + 30, self.t - 60), "t": 0.0})
            self.next_heart = random.uniform(11, 15)

        # ---- update dangers + hit checks
        hit = False
        for L in self.lasers:
            L["t"] += dt
            if L["warn"] <= L["t"] < L["warn"] + L["fire"]:
                if L["dir"] == "h" and abs(self.py - L["pos"]) < CUP_RADIUS + 5:
                    hit = True
                if L["dir"] == "v" and abs(self.px - L["pos"]) < CUP_RADIUS + 5:
                    hit = True
        self.lasers = [L for L in self.lasers if L["t"] < L["warn"] + L["fire"] + 0.25]

        for B in self.bombs:
            B["t"] += dt
            if B["t"] >= B["fuse"] and not B["boomed"]:
                B["boomed"] = True
                self.shake = max(self.shake, 0.2)
                self._burst(B["x"], B["y"], 26, [(255, 200, 80), (255, 120, 40), (255, 240, 200)], 260)
            if B["fuse"] <= B["t"] < B["fuse"] + 0.18 and math.hypot(self.px - B["x"], self.py - B["y"]) < B["r"] + CUP_RADIUS * 0.6:
                hit = True
        self.bombs = [B for B in self.bombs if B["t"] < B["fuse"] + 0.45]

        for C in self.cutlery:
            C["x"] += C["vx"] * dt
            C["y"] += C["vy"] * dt
            C["ang"] += C["spin"] * dt
            dx, dy = math.cos(C["ang"]) * 17, math.sin(C["ang"]) * 17
            if _seg_dist(self.px, self.py, C["x"] - dx, C["y"] - dy, C["x"] + dx, C["y"] + dy) < CUP_RADIUS:
                hit = True
        self.cutlery = [C for C in self.cutlery if self.l - 80 < C["x"] < self.r + 80 and self.b - 80 < C["y"] < self.t + 80]

        for P in self.pickups:
            P["t"] += dt
            if math.hypot(self.px - P["x"], self.py - P["y"]) < 26:
                P["t"] = 99
                self._gain_life(P["x"], P["y"])
        self.pickups = [P for P in self.pickups if P["t"] < 7]

        self.invuln = max(0.0, self.invuln - dt)
        self.shake = max(0.0, self.shake - dt)
        self.flash = max(0.0, self.flash - dt)
        if hit and self.invuln <= 0:
            self._hurt()

    # ------------------------------------------------------------ events
    def _spawn_laser(self, d):
        warn = 0.95 - 0.35 * d
        count = 2 if (d > 0.45 and random.random() < 0.5) else 1
        for _ in range(count):
            if random.random() < 0.5:   # horizontal beam, often near the player's height
                y = self.py + random.uniform(-60, 60) if random.random() < 0.6 else random.uniform(self.b + 20, self.t - 40)
                self.lasers.append({"dir": "h", "pos": min(self.t - 40, max(self.b + 15, y)), "t": 0.0,
                                    "warn": warn, "fire": 0.4})
            else:                       # vertical beam
                x = self.px + random.uniform(-70, 70) if random.random() < 0.6 else random.uniform(self.l + 20, self.r - 20)
                self.lasers.append({"dir": "v", "pos": min(self.r - 15, max(self.l + 15, x)), "t": 0.0,
                                    "warn": warn, "fire": 0.4})

    def _spawn_bomb(self, d):
        if random.random() < 0.6:       # land near the cup so you have to move
            x, y = self.px + random.uniform(-80, 80), self.py + random.uniform(-60, 60)
        else:
            x, y = random.uniform(self.l, self.r), random.uniform(self.b, self.t - 30)
        x = min(self.r - 25, max(self.l + 25, x))
        y = min(self.t - 45, max(self.b + 25, y))
        self.bombs.append({"x": x, "y": y, "t": 0.0, "fuse": 1.6 - 0.5 * d, "r": 58 + 12 * d, "boomed": False})

    def _spawn_cutlery(self, d):
        from_left = random.random() < 0.5
        x = self.l - 30 if from_left else self.r + 30
        y = random.uniform(self.b + 15, self.t - 40)
        speed = random.uniform(170, 230) + 120 * d
        aim_y = self.py + random.uniform(-40, 40)
        ang = math.atan2(aim_y - y, (self.px - x) or 1)
        kind = random.choice(("knife", "fork"))
        self.cutlery.append({"kind": kind, "x": x, "y": y, "vx": math.cos(ang) * speed,
                             "vy": math.sin(ang) * speed, "ang": ang,
                             "spin": 0.0 if kind == "knife" else random.choice((-1, 1)) * random.uniform(5, 9)})

    def _hurt(self):
        self.lives -= 1
        self.heart_anim[self.lives] = 0.0
        self.invuln = INVULNERABLE
        self.shake = 0.3
        self.flash = 0.35
        self._burst(self.px, self.py, 18, [CYAN, (180, 240, 255), WHITE], 200)   # water splash
        if self.lives <= 0:
            self.state = "lose"
            self.txt_big.text = "Game Over"
            self.txt_big.color = RED
            self.txt_info.text = f"You lasted {self.elapsed:.0f} seconds.\nThe food isn't here yet - try again!"
            self.button = GameButton("Retry", self.cx, self.cy - 52)

    def _gain_life(self, x, y):
        if self.lives < MAX_LIVES:
            self.heart_anim[self.lives] = 0.0
            self.lives += 1
        self._burst(x, y, 14, [RED, (255, 170, 190), WHITE], 150)
        self.txt_float.append([arcade.Text("+1", x, y, (255, 120, 140), 16, anchor_x="center",
                                           anchor_y="center", bold=True), 0.0])

    def _win(self):
        self.state = "win"
        self.txt_big.text = "Your food is here!"
        self.txt_big.color = GOLD
        if self.orders:
            items = ", ".join(f"{n} x{c}" if c > 1 else n for n, c, _ in self.orders)
        else:
            items = "your order"
        self.txt_info.text = f"Serving: {items}\nYou survived with {self.lives} heart{'s' if self.lives != 1 else ''} left."
        self.button = GameButton("Continue", self.cx, self.cy - 52)
        for _ in range(70):              # confetti
            self.parts.append({"x": random.uniform(self.l, self.r), "y": self.t + random.uniform(0, 60),
                               "vx": random.uniform(-40, 40), "vy": random.uniform(-160, -60),
                               "age": 0.0, "life": random.uniform(1.6, 2.6), "size": random.uniform(2, 4),
                               "col": random.choice([GOLD, CYAN, RED, (140, 255, 140), WHITE]), "g": 40})

    def _burst(self, x, y, n, colours, speed):
        for _ in range(n):
            a = random.uniform(0, 2 * math.pi)
            v = random.uniform(0.3, 1.0) * speed
            self.parts.append({"x": x, "y": y, "vx": math.cos(a) * v, "vy": math.sin(a) * v, "age": 0.0,
                               "life": random.uniform(0.35, 0.7), "size": random.uniform(2, 4),
                               "col": random.choice(colours), "g": -220})

    def _update_parts(self, dt):
        for p in self.parts:
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] += p["g"] * dt
            p["age"] += dt
        self.parts = [p for p in self.parts if p["age"] < p["life"]]
        for f in self.txt_float:
            f[1] += dt
            f[0].y += 40 * dt
            f[0].color = (255, 120, 140, int(255 * max(0.0, 1 - f[1] / 0.9)))
        self.txt_float = [f for f in self.txt_float if f[1] < 0.9]
        for i, a in enumerate(self.heart_anim):
            if a is not None:
                self.heart_anim[i] = a + dt if a + dt < 0.5 else None

    # ------------------------------------------------------------ drawing
    def draw(self):
        ox = oy = 0.0
        if self.shake > 0:
            m = 6 * self.shake / 0.3
            ox, oy = random.uniform(-m, m), random.uniform(-m, m)
        self._draw_background()
        if self.state == "title":
            self._draw_title()
            return
        self._draw_dangers(ox, oy)
        self._draw_player(ox, oy)
        for p in self.parts:
            k = 1 - p["age"] / p["life"]
            arcade.draw_circle_filled(p["x"] + ox, p["y"] + oy, p["size"] * (0.5 + 0.5 * k), (*p["col"], int(255 * k)))
        for f in self.txt_float:
            f[0].draw()
        self._draw_hud()
        if self.flash > 0:                                   # red edge flash on hit
            a = int(160 * self.flash / 0.35)
            for i in range(4):
                g = 4 + i * 5
                arcade.draw_lrbt_rectangle_outline(self.l + g, self.r - g, self.b + g, self.t - g,
                                                   (255, 40, 60, a // (i + 1)), 8)
        if self.state in ("win", "lose"):
            self._draw_end_panel()

    def _draw_background(self):
        # vertical gradient made of bands
        bands = 12
        for i in range(bands):
            k = i / (bands - 1)
            col = tuple(int(BG_BOTTOM[c] + (BG_TOP[c] - BG_BOTTOM[c]) * k) for c in range(3))
            b = self.b - 30 + (self.h + 60) * i / bands
            arcade.draw_lrbt_rectangle_filled(self.l - 40, self.r + 40, b, b + (self.h + 60) / bands + 1, col)
        # slowly scrolling grid
        step = 32
        off = (self.clock * 12) % step
        for gx in range(int(self.l - step), int(self.r + step), step):
            arcade.draw_line(gx + off, self.b - 30, gx + off, self.t + 30, (90, 110, 200, 22), 1)
        for gy in range(int(self.b - step), int(self.t + step), step):
            arcade.draw_line(self.l - 40, gy + off, self.r + 40, gy + off, (90, 110, 200, 22), 1)
        for x, y, ph in self.stars:                          # twinkling dots
            a = int(60 + 60 * math.sin(self.clock * 2 + ph))
            arcade.draw_circle_filled(x, y, 1.3, (200, 220, 255, a))

    def _draw_title(self):
        bob = math.sin(self.clock * 3) * 5
        self.cup.center_x, self.cup.center_y = self.cx, self.cy + bob
        self.cup.angle = math.sin(self.clock * 2) * 6
        self.cup.alpha = 255
        self.cup_list.draw()
        glow = int(120 + 80 * math.sin(self.clock * 4))
        self.txt_title.color = (*CYAN, 255)
        arcade.draw_lrbt_rectangle_filled(self.cx - 140, self.cx + 140, self.cy + 70, self.cy + 106, (90, 225, 255, 25))
        self.txt_title.draw()
        self.txt_sub.draw()
        self.txt_ctrl.draw()
        self.txt_start.color = (*GOLD, glow + 55)
        self.txt_start.draw()

    def _draw_dangers(self, ox, oy):
        # lasers
        for L in self.lasers:
            t = L["t"]
            if t < L["warn"]:                                # warning: flashing dashed line + markers
                blink = 140 if int(t * 10) % 2 == 0 else 60
                self._dashed(L, (255, 60, 80, blink), ox, oy)
            else:                                            # firing beam
                k = 1.0 if t < L["warn"] + L["fire"] else max(0.0, 1 - (t - L["warn"] - L["fire"]) / 0.25)
                for width, col in ((26, (255, 40, 70, int(60 * k))), (12, (255, 70, 90, int(160 * k))),
                                   (4, (255, 240, 245, int(255 * k)))):
                    self._beam(L, width, col, ox, oy)
        # bombs
        for B in self.bombs:
            x, y, t = B["x"] + ox, B["y"] + oy, B["t"]
            if t < B["fuse"]:
                p = t / B["fuse"]
                arcade.draw_circle_filled(x, y, B["r"], (255, 50, 60, int(25 + 35 * p)))   # blast area
                arcade.draw_circle_outline(x, y, B["r"], (255, 70, 80, 150), 2)
                arcade.draw_arc_outline(x, y, B["r"] * 2 - 8, B["r"] * 2 - 8, (255, 200, 90, 220),
                                        90, 90 + 360 * (1 - p), 3)          # fuse timer ring
                fast = 4 + 14 * p
                body = (60, 60, 70) if math.sin(t * fast * 3.14) > 0 else (150, 40, 50)
                arcade.draw_circle_filled(x, y, 12, body)
                arcade.draw_circle_filled(x - 4, y + 4, 3, (200, 200, 210))
                arcade.draw_line(x + 6, y + 9, x + 11, y + 15, (200, 160, 110), 3)
                if int(t * 20) % 2 == 0:
                    arcade.draw_circle_filled(x + 12, y + 17, 3, (255, 230, 120))
            else:                                            # explosion
                k = (t - B["fuse"]) / 0.45
                arcade.draw_circle_filled(x, y, B["r"] * (0.6 + 0.5 * k), (255, 160, 60, int(200 * (1 - k))))
                arcade.draw_circle_filled(x, y, B["r"] * (0.35 + 0.3 * k), (255, 240, 190, int(230 * (1 - k))))
                arcade.draw_circle_outline(x, y, B["r"] * (0.8 + 0.6 * k), (255, 220, 150, int(220 * (1 - k))), 4)
        # heart pickups
        for P in self.pickups:
            a = 255 if P["t"] < 5.5 else (255 if int(P["t"] * 8) % 2 == 0 else 80)   # blink before vanishing
            s = 10 + 1.5 * math.sin(self.clock * 6)
            arcade.draw_circle_filled(P["x"] + ox, P["y"] + oy, 18, (255, 90, 120, 40))
            draw_heart(P["x"] + ox, P["y"] + oy + math.sin(self.clock * 3) * 3, s, True, a)
        # cutlery
        for C in self.cutlery:
            self._draw_cutlery(C, ox, oy)

    def _dashed(self, L, col, ox, oy):
        if L["dir"] == "h":
            y = L["pos"] + oy
            x = self.l
            while x < self.r:
                arcade.draw_line(x + ox, y, min(self.r, x + 12) + ox, y, col, 2)
                x += 22
            for ex in (self.l + 10, self.r - 10):
                arcade.draw_polygon_filled([(ex - 7 + ox, y - 7), (ex + 7 + ox, y - 7), (ex + ox, y + 7)], col)
        else:
            x = L["pos"] + ox
            y = self.b
            while y < self.t:
                arcade.draw_line(x, y + oy, x, min(self.t, y + 12) + oy, col, 2)
                y += 22
            for ey in (self.b + 10, self.t - 10):
                arcade.draw_polygon_filled([(x - 7, ey - 7 + oy), (x + 7, ey - 7 + oy), (x, ey + 7 + oy)], col)

    def _beam(self, L, width, col, ox, oy):
        if L["dir"] == "h":
            arcade.draw_line(self.l - 20, L["pos"] + oy, self.r + 20, L["pos"] + oy, col, width)
        else:
            arcade.draw_line(L["pos"] + ox, self.b - 20, L["pos"] + ox, self.t + 20, col, width)

    def _draw_cutlery(self, C, ox, oy):
        x, y, a = C["x"] + ox, C["y"] + oy, C["ang"]
        steel, dark = (205, 212, 225), (110, 70, 45)
        if C["kind"] == "knife":
            blade = _rot([(-2, -4), (18, -3), (22, 0), (18, 4), (-2, 4)], a, x, y)
            handle = _rot([(-20, -3), (-2, -3), (-2, 3), (-20, 3)], a, x, y)
            arcade.draw_polygon_filled(blade, steel)
            arcade.draw_polygon_outline(blade, (120, 130, 150), 1)
            arcade.draw_polygon_filled(handle, dark)
        else:
            handle = _rot([(-20, -2.5), (4, -2.5), (4, 2.5), (-20, 2.5)], a, x, y)
            arcade.draw_polygon_filled(handle, steel)
            head = _rot([(4, -7), (10, -7), (10, 7), (4, 7)], a, x, y)
            arcade.draw_polygon_filled(head, steel)
            for ty in (-6, -2, 2, 6):
                p1, p2 = _rot([(10, ty), (21, ty)], a, x, y)
                arcade.draw_line(p1[0], p1[1], p2[0], p2[1], steel, 2)

    def _draw_player(self, ox, oy):
        if self.state == "lose":
            return
        self.cup.center_x, self.cup.center_y = self.px + ox, self.py + oy
        self.cup.angle = max(-18, min(18, self.vx * 0.06))   # leans into the movement
        blink = self.invuln > 0 and int(self.invuln * 14) % 2 == 0
        self.cup.alpha = 90 if blink else 255
        arcade.draw_circle_filled(self.px + ox, self.py + oy - CUP_HEIGHT * 0.45, 16, (0, 0, 0, 50))   # shadow
        self.cup_list.draw()

    def _draw_hud(self):
        # hearts, top-left
        for i in range(MAX_LIVES):
            hx, hy = self.l + 18 + i * 26, self.t - 16
            anim = self.heart_anim[i]
            s = 9
            if anim is not None:
                s *= 1 + 0.5 * math.sin(math.pi * anim / 0.5)   # pop when gained/lost
            draw_heart(hx, hy, s, filled=i < self.lives)
        # food countdown, top-centre, with a progress bar
        left = max(0.0, FOOD_TIME - self.elapsed)
        self.txt_timer.text = f"Food arrives in {math.ceil(left)}s" if self.state == "play" else ""
        self.txt_timer.draw()
        bw = 150
        bl, bb = self.cx - bw / 2, self.t - 30
        arcade.draw_lrbt_rectangle_filled(bl, bl + bw, bb, bb + 4, (255, 255, 255, 40))
        arcade.draw_lrbt_rectangle_filled(bl, bl + bw * min(1.0, self.elapsed / FOOD_TIME), bb, bb + 4, GOLD)

    def _draw_end_panel(self):
        arcade.draw_lrbt_rectangle_filled(self.l - 40, self.r + 40, self.b - 30, self.t + 30, (5, 8, 20, 170))
        pw, ph = min(380, self.w - 40), 180
        arcade.draw_lrbt_rectangle_filled(self.cx - pw / 2, self.cx + pw / 2, self.cy - ph / 2, self.cy + ph / 2,
                                          (20, 26, 50, 235))
        arcade.draw_lrbt_rectangle_outline(self.cx - pw / 2, self.cx + pw / 2, self.cy - ph / 2, self.cy + ph / 2,
                                           GOLD if self.state == "win" else RED, 2)
        self.txt_big.draw()
        self.txt_info.draw()
        self.button.draw()

"""
MenuBook - Gourmet Bar menu: book on the table -> "Open" -> zoom -> cover flips
open -> Food | Beverages spread -> flip again closes onto the back cover.
Works on Arcade 3.3.3 / Python 3.12.

Images (Assets/Scene2_Object/Menu/):
    cover.png        flat front cover (embossing, sheen and spine are added in code)
    food.png         left page of the open spread
    beverages.png    right page of the open spread
    cover_table.png  angled photo of the book, shown lying on the table

The back cover is made in code from cover.png (text removed, border kept).

States: "waiting" -> "on_table" -> "zooming" -> "hold" -> "open"
"""
import math
import os

import arcade
from PIL import Image, ImageChops, ImageDraw, ImageFilter

from Objects.animationObject import animationObject
from Objects.Scene2.MenuOrdering import MenuOrdering

# ---------------------------------------------------------------- settings
ASSET_DIR = "Assets/Scene2_Object/Menu"
COVER = os.path.join(ASSET_DIR, "cover.png")
FOOD = os.path.join(ASSET_DIR, "food.png")
BEVERAGES = os.path.join(ASSET_DIR, "beverages.png")
COVER_TABLE = os.path.join(ASSET_DIR, "cover_table.png")

PAGE_W, PAGE_H = 340, 340      # size of ONE page when the book is open
FLIP_TIME = 0.7                # seconds per page flip
ZOOM_TIME = 0.5                # seconds for table -> centre
HOLD_TIME = 0.6                # pause on the closed cover before it opens
SWIPE_DISTANCE = 40            # px of drag that counts as a swipe
BOARD = (22, 42, 32, 255)      # dark green of the cover boards


# ================================================================ image effects
def _load(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"MenuBook: missing image '{path}'")
    img = Image.open(path).convert("RGBA")
    return img.crop(img.getchannel("A").getbbox())       # trim transparent margin


def _gradient(w, h, a0, a1, power=1.0):
    """Horizontal alpha mask from a0 (left) to a1 (right)."""
    line = Image.new("L", (w, 1))
    for x in range(w):
        t = (x / max(1, w - 1)) ** power
        line.putpixel((x, 0), int(a0 + (a1 - a0) * t))
    return line.resize((w, h))


def _overlay(img, color, mask, box=(0, 0)):
    layer = Image.new("RGBA", mask.size, color)
    tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
    tmp.paste(layer, box, mask)
    return Image.alpha_composite(img, tmp)


def emboss_cover(img, spine_side="left"):
    """Gold-foil emboss/deboss + leather sheen + spine hinge on a cover image."""
    w, h = img.size
    alpha = img.getchannel("A")

    # 1. emboss: gold pixels get a dark lower-right edge and a light upper-left edge
    gold = img.convert("L").point(lambda v: 255 if v > 110 else 0)
    gold = ImageChops.multiply(gold.filter(ImageFilter.GaussianBlur(0.8)), alpha)
    out = img.copy()
    out = _overlay(out, (5, 15, 10, 210), ImageChops.offset(gold, 2, 2))
    out = _overlay(out, (255, 240, 205, 150), ImageChops.offset(gold, -1, -1))
    out.paste(img, (0, 0), gold)                          # gold stays on top

    # 2. leather sheen: soft diagonal light from the top-left
    sheen = Image.linear_gradient("L").rotate(45, expand=True).resize((w, h))
    sheen = sheen.point(lambda v: int(max(0, 255 - v * 1.6) * 0.22))
    out = _overlay(out, (255, 255, 255, 255), sheen)

    # 3. spine: dark band + hinge groove on the spine side
    sw = int(w * 0.10)
    band = _gradient(sw, h, 150, 0, 1.6)
    groove_x = int(w * 0.055)
    if spine_side == "right":
        band = band.transpose(Image.FLIP_LEFT_RIGHT)
        out = _overlay(out, (0, 0, 0, 255), band, (w - sw, 0))
        groove_x = w - groove_x
    else:
        out = _overlay(out, (0, 0, 0, 255), band)
    d = ImageDraw.Draw(out)
    d.line((groove_x, 0, groove_x, h), fill=(0, 0, 0, 120), width=2)
    d.line((groove_x + 2, 0, groove_x + 2, h), fill=(255, 255, 255, 35), width=1)

    out.putalpha(alpha)                                   # keep rounded corners
    return out


def make_back_cover(cover):
    """Front cover with the title area painted over -> plain back cover."""
    w, h = cover.size
    back = cover.copy()
    sample = cover.crop((int(w * 0.10), int(h * 0.25), int(w * 0.18), int(h * 0.75)))
    fill = sample.resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rectangle((w * 0.09, h * 0.09, w * 0.91, h * 0.91), fill=255)
    back.paste(Image.new("RGBA", (w, h), fill), (0, 0), m.filter(ImageFilter.GaussianBlur(4)))
    return back


PAGE_MARGIN = 9                                           # green board visible around the paper


def paper_box(spine_side):
    """(x, y, w, h) of the paper inside a page canvas (y measured from the top)."""
    m = PAGE_MARGIN
    px0 = m if spine_side == "right" else 0               # left page: board on left/top/bottom
    return px0, m, PAGE_W - m, PAGE_H - 2 * m


def make_page(img, spine_side):
    """Paper page on a green board: stacked page edges + gutter shadow at the spine."""
    m = PAGE_MARGIN
    canvas = Image.new("RGBA", (PAGE_W, PAGE_H), BOARD)
    d = ImageDraw.Draw(canvas)
    px0, _, pw, _ = paper_box(spine_side)
    px1 = px0 + pw
    # stacked page edges peeking out under the top page
    for i, shade in ((4, (200, 190, 165, 255)), (2, (225, 215, 190, 255))):
        x0 = px0 - i if spine_side == "right" else px0
        x1 = px1 if spine_side == "right" else px1 + i
        d.rectangle((x0, m - i, x1 - 1, PAGE_H - m + i - 1), fill=shade)
    paper = img.resize((px1 - px0, PAGE_H - 2 * m), Image.Resampling.LANCZOS)
    canvas.paste(paper, (px0, m), paper)

    # gutter shadow (paper curving into the spine)
    gw = int(PAGE_W * 0.16)
    g = _gradient(gw, PAGE_H, 0, 130, 2.2)                # dark at the right end
    if spine_side == "right":
        canvas = _overlay(canvas, (40, 25, 10, 255), g, (PAGE_W - gw, 0))
    else:
        canvas = _overlay(canvas, (40, 25, 10, 255), g.transpose(Image.FLIP_LEFT_RIGHT))
    return canvas


def _grad_texture(name, opaque_side):
    img = Image.new("RGBA", (64, 8), (255, 255, 255, 255))
    mask = _gradient(64, 8, 255, 0, 1.5) if opaque_side == "left" \
        else _gradient(64, 8, 0, 255, 1.5)
    img.putalpha(mask)
    return arcade.Texture(img, hash=name)


# ================================================================ button
class SimpleButton:
    def __init__(self, text, x, y, w=140, h=46):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.visible = False
        self.hover = False
        self.label = arcade.Text(text, x, y, (240, 225, 190), 18,
                                 anchor_x="center", anchor_y="center", bold=True)

    def contains(self, px, py):
        return (self.visible and abs(px - self.x) <= self.w / 2
                and abs(py - self.y) <= self.h / 2)

    def draw(self):
        if not self.visible:
            return
        l, r = self.x - self.w / 2, self.x + self.w / 2
        b, t = self.y - self.h / 2, self.y + self.h / 2
        arcade.draw_lrbt_rectangle_filled(l + 3, r + 3, b - 3, t - 3, (0, 0, 0, 90))
        col = (40, 75, 55) if self.hover else (22, 42, 32)
        arcade.draw_lrbt_rectangle_filled(l, r, b, t, col)
        arcade.draw_lrbt_rectangle_outline(l, r, b, t, (205, 175, 110), 2)
        self.label.draw()


# ================================================================ menu book
def _ease(t):
    return (1 - math.cos(math.pi * t)) / 2


class MenuBook(animationObject):
    def __init__(self, x, y, w, h, screen_w, screen_h, tilt=8,
                 on_order=None, order_target=(0, 0), on_done=None):
        # the MenuBook sprite itself = the angled book photo lying on the table
        super().__init__("MenuBook", COVER_TABLE, x, y, w, h)
        self.table_pos = (x, y)
        self.tilt = tilt                    # starting angle of the zoom animation
        self.state = "waiting"
        self.visible = False

        self.screen_w, self.screen_h = screen_w, screen_h
        self.spine_x = screen_w / 2
        self.page_y = screen_h / 2 + 30

        # ---- textures: [front cover, food, beverages, back cover]
        cover = _load(COVER).resize((PAGE_W, PAGE_H), Image.Resampling.LANCZOS)
        imgs = [emboss_cover(cover, "left"),
                make_page(_load(FOOD), "right"),
                make_page(_load(BEVERAGES), "left"),
                emboss_cover(make_back_cover(cover), "right")]
        self.textures_list = [arcade.Texture(im, hash=f"menubook_{i}") for i, im in enumerate(imgs)]

        # ---- clickable dishes on the Food (left) and Beverages (right) pages
        page_top = self.page_y + PAGE_H / 2
        self.orders = MenuOrdering(
            {"food": (imgs[1], paper_box("right"), self.spine_x - PAGE_W, page_top),
             "beverages": (imgs[2], paper_box("left"), self.spine_x, page_top)},
            on_order=on_order, target=order_target)
        self.press_dish = None

        # spread s: left = tex[2s-1], right = tex[2s]
        #   0 = closed cover | 1 = Food + Beverages | 2 = closed on back cover
        self.spread = 0
        self.max_spread = len(self.textures_list) // 2

        # ---- sprites used while the book is open
        self.lpage = arcade.Sprite(self.textures_list[0])
        self.rpage = arcade.Sprite(self.textures_list[0])
        self.fpage = arcade.Sprite(self.textures_list[0])
        self.fold_shadow = arcade.Sprite(_grad_texture("menu_grad_l", "left"))
        self.fold_light = arcade.Sprite(_grad_texture("menu_grad_r", "right"))
        self.grad_left = self.fold_shadow.texture
        self.grad_right = self.fold_light.texture
        self.open_sprites = arcade.SpriteList()
        self.open_sprites.extend([self.lpage, self.rpage, self.fold_shadow,
                                  self.fpage, self.fold_light])
        self.fold_shadow.color = (0, 0, 0)
        self.fold_shadow.visible = self.fold_light.visible = False
        self.lpage.center_x = self.spine_x - PAGE_W / 2
        self.rpage.center_x = self.spine_x + PAGE_W / 2
        for s in self.open_sprites:
            s.center_y = self.page_y

        # ---- animation state
        self.flip_t = None          # None = idle, else 0..1
        self.flip_dir = None        # "next" / "prev"
        self.zoom_t = 0.0
        self.hold_t = 0.0
        self.overlay_alpha = 0
        self.drag_start = None

        # ---- buttons (bottom, middle-left)
        # buttons sit under the floor line so they don't cover the furniture
        self.open_button = SimpleButton("Open", screen_w * 0.35, 32)
        self.close_button = SimpleButton("Close", screen_w * 0.35, 32)
        # "Done" appears next to Close once at least one dish is ordered
        self.done_button = SimpleButton("Done", screen_w * 0.65, 32)
        self.on_done = on_done
        self.hint = arcade.Text("Click or swipe the page  •  ← →  •  Esc to close",
                                screen_w / 2, self.page_y + PAGE_H / 2 + 18,
                                (240, 230, 210), 12, anchor_x="center")
        self._refresh_spread()

    def loadTexture(self):
        w, h = int(self.obj_size[0]), int(self.obj_size[1])
        img = _load(self.image_path).resize((w, h), Image.Resampling.LANCZOS)
        self.texture = arcade.Texture(img, hash=f"menubook_table_{w}x{h}")
        self.scale = 1.0

    # ------------------------------------------------------------ public API
    def deliver(self):
        """Call this when the waiter puts the menu on the table."""
        if self.state == "waiting":
            self.state = "on_table"
            self.visible = True
            self.open_button.visible = True

    def open(self):
        if self.state != "on_table":
            return
        self.state = "zooming"
        self.zoom_t = 0.0
        self.visible = False                      # hide the table book
        self.open_button.visible = False
        self.spread = 0
        self._refresh_spread()

    def close(self):
        if self.state != "open" or self.flip_t is not None:
            return
        self.state = "on_table"
        self.visible = True
        self.open_button.visible = True
        self.close_button.visible = False
        self.overlay_alpha = 0

    def start_flip(self, direction):
        if self.state != "open" or self.flip_t is not None:
            return
        if direction == "next" and self.spread >= self.max_spread:
            return
        if direction == "prev" and self.spread <= 1:  # don't flip back onto the front cover
            return
        self.flip_dir = direction
        self.flip_t = 0.0
        s = self.spread
        if direction == "next":
            under = self._tex(2 * s + 2)              # page revealed on the right
            self.rpage.visible = under is not None
            if under: self.rpage.texture = under
        else:
            under = self._tex(2 * s - 3)              # page revealed on the left
            self.lpage.visible = under is not None
            if under: self.lpage.texture = under
        self.fpage.visible = True
        self._update_flip(0)                          # place the page before the next draw

    def total_ordered(self):
        return sum(d.count for d in self.orders.dishes)

    def ordered_items(self):
        """[(name, count, price), ...] for every dish ordered at least once."""
        return [(d.name, d.count, d.price) for d in self.orders.dishes if d.count > 0]

    def dish_at(self, x, y):
        """The dish under (x, y) when dishes can be ordered, else None."""
        return self.orders.dish_at(x, y) if self._dishes_active() else None

    # ------------------------------------------------------------ helpers
    def _dishes_active(self):
        """Dishes respond only on the open Food/Beverages spread, not mid-flip."""
        return self.state == "open" and self.flip_t is None and self.spread == 1

    def _tex(self, i):
        return self.textures_list[i] if 0 <= i < len(self.textures_list) else None

    def _refresh_spread(self):
        l, r = self._tex(2 * self.spread - 1), self._tex(2 * self.spread)
        self.lpage.visible = l is not None
        self.rpage.visible = r is not None
        if l: self.lpage.texture = l
        if r: self.rpage.texture = r
        for spr in (self.lpage, self.rpage):
            spr.scale = 1.0
            spr.angle = 0
            spr.color = (255, 255, 255, 255)
        self.lpage.center_x = self.spine_x - PAGE_W / 2
        self.rpage.center_x = self.spine_x + PAGE_W / 2
        self.rpage.center_y = self.page_y
        self.fpage.visible = False
        self.fold_shadow.visible = self.fold_light.visible = False

    # ------------------------------------------------------------ per frame
    def update(self, delta_time: float = 1 / 60, *args, **kwargs):
        self.orders.update(delta_time, self._dishes_active())
        self.done_button.visible = self.state == "open" and self.total_ordered() > 0
        if self.state == "zooming":
            self._update_zoom(delta_time)
        elif self.state == "hold":
            self.hold_t += delta_time
            if self.hold_t >= HOLD_TIME:
                self.state = "open"
                self.close_button.visible = True
                self.start_flip("next")           # cover swings open by itself
        elif self.state == "open":
            self.overlay_alpha = min(160, self.overlay_alpha + 600 * delta_time)
            if self.flip_t is not None:
                self._update_flip(delta_time)

    def _update_zoom(self, dt):
        self.zoom_t = min(1.0, self.zoom_t + dt / ZOOM_TIME)
        e = _ease(self.zoom_t)
        sx, sy = self.table_pos
        tx, ty = self.spine_x + PAGE_W / 2, self.page_y
        start_scale = self.obj_size[0] / PAGE_W
        spr = self.rpage
        spr.center_x = sx + (tx - sx) * e
        spr.center_y = sy + (ty - sy) * e
        spr.scale = start_scale + (1 - start_scale) * e
        spr.angle = self.tilt * (1 - e)
        self.overlay_alpha = 160 * e
        if self.zoom_t >= 1.0:
            self.state = "hold"
            self.hold_t = 0.0
            self._refresh_spread()

    def _update_flip(self, dt):
        self.flip_t = min(1.0, self.flip_t + dt / FLIP_TIME)
        e = _ease(self.flip_t)
        lift = math.sin(math.pi * e)              # 0 -> 1 (edge-on) -> 0
        first_half = e < 0.5
        sx = max(abs(1 - 2 * e), 0.001)           # 1 -> 0 -> 1
        on_right = (self.flip_dir == "next") == first_half

        # front face before the midpoint, back face after it
        s = self.spread
        if self.flip_dir == "next":
            idx = 2 * s if first_half else 2 * s + 1
        else:
            idx = 2 * s - 1 if first_half else 2 * s - 2
        fp = self.fpage
        fp.texture = self.textures_list[idx]

        # pivot on the spine, not on the sprite's centre
        w = PAGE_W * sx
        fp.scale = (sx, 1 + 0.07 * lift)          # slight bulge = page curl
        fp.center_x = self.spine_x + (w / 2 if on_right else -w / 2)
        fp.center_y = self.page_y + 10 * lift     # page lifts off the book
        shade = int(255 - 110 * lift)             # darker when edge-on
        fp.color = (shade, shade, shade, 255)

        edge = self.spine_x + (w if on_right else -w)

        # soft shadow the lifted page casts on the page underneath
        sh = self.fold_shadow
        sh.visible = lift > 0.02
        sh.texture = self.grad_left if on_right else self.grad_right
        sh.width = max(1.0, 80 * lift)
        sh.height = PAGE_H
        sh.center_x = edge + (sh.width / 2 if on_right else -sh.width / 2)
        sh.center_y = self.page_y
        sh.alpha = int(170 * lift)

        # light catching the curled outer edge of the turning page
        lt = self.fold_light
        lw = min(w, 45) * lift
        lt.visible = lw > 1
        if lt.visible:
            lt.texture = self.grad_right if on_right else self.grad_left
            lt.width = lw
            lt.height = PAGE_H * (1 + 0.07 * lift)
            lt.center_x = edge - lw / 2 if on_right else edge + lw / 2
            lt.center_y = fp.center_y
            lt.alpha = int(110 * lift)

        # page underneath gets a little darker while the page is lifted
        under = self.rpage if self.flip_dir == "next" else self.lpage
        u = int(255 - 60 * lift)
        under.color = (u, u, u, 255)

        if self.flip_t >= 1.0:
            self.spread += 1 if self.flip_dir == "next" else -1
            self.flip_t = None
            self._refresh_spread()

    # ------------------------------------------------------------ drawing
    def draw_overlay(self):
        """Draw AFTER the scene's sprites so the open book sits on top."""
        if self.state in ("zooming", "hold", "open"):
            arcade.draw_lrbt_rectangle_filled(0, self.screen_w, 0, self.screen_h,
                                              (0, 0, 0, int(self.overlay_alpha)))
            if self.state == "hold" or (self.state == "open" and self.flip_t is None
                                        and self.spread in (0, self.max_spread)):
                self._draw_closed_thickness()
            elif self.state == "open":
                self._draw_book_shadow()
            self.open_sprites.draw()
            self.orders.draw(self._dishes_active())
            if self.state == "open":
                self.hint.draw()
        self.open_button.draw()
        self.close_button.draw()
        self.done_button.draw()

    def _draw_closed_thickness(self):
        """Pages + back board stacked under a closed book."""
        spr = self.rpage if self.rpage.visible else self.lpage
        l, r, b, t = spr.left, spr.right, spr.bottom, spr.top
        arcade.draw_lrbt_rectangle_filled(l + 10, r + 10, b - 14, t - 6, (0, 0, 0, 100))
        arcade.draw_lrbt_rectangle_filled(l + 6, r + 6, b - 7, t - 6, BOARD)
        arcade.draw_lrbt_rectangle_filled(l + 4, r + 3, b - 4, t - 4, (215, 205, 180))
        for i in range(1, 4):                     # thin lines = individual pages
            arcade.draw_line(r + 3 - i, b - i, r + 3 - i, t - 4, (175, 165, 140), 1)

    def _draw_book_shadow(self):
        l = self.spine_x - (PAGE_W if self.lpage.visible else 0)
        r = self.spine_x + (PAGE_W if self.rpage.visible else 0)
        b, t = self.page_y - PAGE_H / 2, self.page_y + PAGE_H / 2
        arcade.draw_lrbt_rectangle_filled(l + 8, r + 8, b - 10, t - 4, (0, 0, 0, 110))

    # ------------------------------------------------------------ input
    def on_mouse_motion(self, x, y):
        self.orders.set_mouse(x, y)
        self.open_button.hover = self.open_button.contains(x, y)
        self.close_button.hover = self.close_button.contains(x, y)
        self.done_button.hover = self.done_button.contains(x, y)

    def on_mouse_press(self, x, y):
        if self.open_button.contains(x, y):
            self.open()
            return True
        if self.close_button.contains(x, y):
            self.close()
            return True
        if self.done_button.contains(x, y) and self.flip_t is None:
            if self.on_done:
                self.on_done()
            return True
        if self.state == "open" and self._inside_book(x, y):
            self.drag_start = (x, y)
            self.press_dish = self.dish_at(x, y)
            return True
        return False

    def on_mouse_release(self, x, y):
        if self.drag_start is None:
            return False
        dx = x - self.drag_start[0]
        self.drag_start = None
        pressed, self.press_dish = self.press_dish, None
        if abs(dx) < SWIPE_DISTANCE and pressed is not None and self.dish_at(x, y) is pressed:
            self.orders.order(pressed)         # click on a dish = order it
            return True
        if dx <= -SWIPE_DISTANCE:              # swipe right -> left = next page
            self.start_flip("next")
        elif dx >= SWIPE_DISTANCE:             # swipe left -> right = previous page
            self.start_flip("prev")
        else:                                  # click on empty paper: right half next, left half prev
            self.start_flip("next" if x > self.spine_x else "prev")
        return True

    def on_key_press(self, key):
        if self.state != "open":
            return
        if key == arcade.key.RIGHT:
            self.start_flip("next")
        elif key == arcade.key.LEFT:
            self.start_flip("prev")
        elif key == arcade.key.ESCAPE:
            self.close()

    def _inside_book(self, x, y):
        return (abs(x - self.spine_x) <= PAGE_W
                and abs(y - self.page_y) <= PAGE_H / 2)

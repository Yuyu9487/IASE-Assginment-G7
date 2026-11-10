"""
ChatBubble - a floating speech bubble above a character's head.

    bubble = ChatBubble("How many people?", x, y, name="Waiter", choices=["1", "2", "3+"])
    bubble.update(dt); bubble.draw()
    bubble.done          -> True when all the text is typed out
    bubble.choice_at(x, y) -> index of the clicked choice button, or None

Look: the dialogue-box pictures from Assets/dialogue, a name tag, typewriter text, a little
tail pointing at the speaker. It rises + fades in, then gently floats up and down.
"""
import math

import arcade

arcade.load_font("Assets/fonts/LowresPixel-Regular.otf")
FONT = ("Lower Pixel", "Arial")

# speech bubble background (cream card with a brown border), stretched to the bubble size
BOX = arcade.load_texture("Assets/dialogue/DialogueBox.png")
# name tag background (solid brown pill) behind "Sam" / "Waiter"
NAME_BOX = arcade.load_texture("Assets/dialogue/NameBox3.png")
# answer button background (cream pill with a brown border) behind 1 / 2 / 3+
BUTTON_BOX = arcade.load_texture("Assets/dialogue/NameBox.png")
# folder with the text pictures: Sam.png, Waiter.png (names) and 1.png, 2.png, 3plus.png (answers)
NAMES = "Assets/Scene2_Object/Names"
# little tail under the bubble, pointing down at the speaker (brown outline, cream fill)
TAIL = arcade.load_texture("Assets/dialogue/Tail.png")

TEXT = (104, 71, 53)            # brown, same as the main dialogue box

CHARS_PER_SEC = 35
WIDTH = 220                     # bubble width (world units)
PAD = 12
BTN_W, BTN_H, BTN_GAP = 46, 26, 10
TAG_W, TAG_H = 64, 20           # name tag size
LABEL_H = 13                    # height of the name / answer text pictures


class ChatBubble:
    def __init__(self, text, x, y, name=None, choices=None, sound=None):
        self.full = text
        self.x, self.y = x, y              # tip of the tail (just above the speaker's head)
        self.choices = choices or []
        self.sound = sound
        self.t = 0.0
        self.shown = 0                     # characters typed so far
        self.hover = None

        # name text picture ("Sam.png" / "Waiter.png") and answer text pictures ("3+" -> "3plus.png")
        self.name_pic = arcade.load_texture(f"{NAMES}/{name}.png") if name else None
        self.choice_pics = [arcade.load_texture(f"{NAMES}/{c.replace('+', 'plus')}.png") for c in self.choices]

        self.label = arcade.Text("", 0, 0, TEXT, 13, width=WIDTH - 2 * PAD,
                                 multiline=True, font_name=FONT, anchor_y="top")
        # measure the final height once, so the bubble doesn't grow while typing
        self.label.text = text
        self.text_h = self.label.content_height
        self.label.text = ""
        self.h = self.text_h + 2 * PAD + (BTN_H + PAD if self.choices else 0)

    @property
    def done(self):
        return self.shown >= len(self.full)

    def skip(self):
        self.shown = len(self.full)

    def update(self, dt):
        self.t += dt
        before = self.shown
        self.shown = min(len(self.full), int(self.t * CHARS_PER_SEC))
        if self.sound and self.shown != before and self.shown % 3 == 0:
            self.sound.play()
        self.label.text = self.full[:self.shown]

    # ---------------------------------------------------------------- geometry
    def _box(self):
        """left, bottom of the card (rises in + floats)."""
        rise = max(0.0, 1 - self.t / 0.3) * 12
        bob = math.sin(self.t * 2.5) * 2.5
        return self.x - WIDTH / 2, self.y + 14 - rise + bob

    def _buttons(self):
        l, b = self._box()
        total = len(self.choices) * BTN_W + (len(self.choices) - 1) * BTN_GAP
        x0 = self.x - total / 2
        return [(x0 + i * (BTN_W + BTN_GAP), b + PAD) for i in range(len(self.choices))]

    def choice_at(self, x, y):
        if not self.done:
            return None
        for i, (bl, bb) in enumerate(self._buttons()):
            if bl <= x <= bl + BTN_W and bb <= y <= bb + BTN_H:
                return i
        return None

    def on_mouse_motion(self, x, y):
        self.hover = self.choice_at(x, y)

    # ---------------------------------------------------------------- drawing
    def draw(self):
        alpha = int(255 * min(1.0, self.t / 0.25))
        l, b = self._box()

        # bubble: soft shadow (box picture tinted black, shifted 4px) then the box itself, then the tail
        for shift, color, a in ((4, arcade.color.BLACK, alpha // 4), (0, arcade.color.WHITE, alpha)):
            arcade.draw_texture_rect(BOX, arcade.LBWH(l + shift, b - shift, WIDTH, self.h), color=color, alpha=a)
        arcade.draw_texture_rect(TAIL, arcade.LBWH(self.x - TAIL.width / 2, b + 2 - TAIL.height, TAIL.width, TAIL.height), alpha=alpha)

        if self.name_pic:                  # name tag: brown pill + name picture on top
            self._draw_tag(NAME_BOX, l + 10, b + self.h - 8, TAG_W, TAG_H, self.name_pic, alpha)

        self.label.x, self.label.y = l + PAD, b + self.h - PAD - 4
        self.label.color = (*TEXT, alpha)
        self.label.draw()

        if self.done:                      # answer buttons: button picture (a bit higher on hover) + number picture
            for i, (bl, bb) in enumerate(self._buttons()):
                bb += 3 if i == self.hover else 0
                self._draw_tag(BUTTON_BOX, bl, bb, BTN_W, BTN_H, self.choice_pics[i])

    # background picture with a label picture centred on it (name tag and answer buttons)
    @staticmethod
    def _draw_tag(box, l, b, w, h, pic, alpha=255):
        arcade.draw_texture_rect(box, arcade.LBWH(l, b, w, h), alpha=alpha)
        k = LABEL_H / pic.height
        arcade.draw_texture_rect(pic, arcade.XYWH(l + w / 2, b + h / 2, pic.width * k, LABEL_H), alpha=alpha)

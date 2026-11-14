"""
Customer - Sam inside the bistro.

Re-uses samWalk (the same walking animation + footstep sound as Scene 1b), but instead of
the player holding A / D, the scene tells him where to go:

    sam = Customer(x=-80)
    sam.walk_to(200)          # walks there, then stops
    sam.arrived               # True once he is there
    sam.sit_at(365, 170)      # switch to the seated picture
    sam.update(dt); sam.draw()

Sam's seated picture: if Assets/characters/sam/sit.png exists it is used, otherwise
one is built from idle.png (torso + bent legs cut out of the standing photo).
"""
import os

import arcade
from PIL import Image

from Objects.Scene1.samWalk import samWalk
from Objects.Scene2.Layout import FLOOR_Y

SAM_SCALE = 0.5
SIT_IMAGE = "Assets/characters/sam/sit.png"     # drop a real sitting picture here later (facing LEFT)
IDLE_IMAGE = "Assets/characters/sam/idle.png"


def make_sit_texture():
    """Seated Sam, facing right."""
    if os.path.exists(SIT_IMAGE):
        img = Image.open(SIT_IMAGE).convert("RGBA")
    else:
        idle = Image.open(IDLE_IMAGE).convert("RGBA")      # 340 x 450, facing left
        img = Image.new("RGBA", idle.size)
        img.alpha_composite(idle.crop((120, 345, 230, 450)), (30, 320))   # lower legs + feet
        img.alpha_composite(idle.crop((145, 288, 205, 350)).rotate(-90, expand=True), (80, 285))  # thigh
        img.alpha_composite(idle.crop((0, 0, 340, 298)), (0, 0))          # head + body
    return arcade.Texture(img.transpose(Image.FLIP_LEFT_RIGHT), hash="sam_sit")


class Customer(samWalk):
    def __init__(self, x):
        # standing centre y so his feet touch the floor (feet are 10px above the bottom of the picture)
        super().__init__(x, FLOOR_Y + (225 - 10) * SAM_SCALE, SAM_SCALE)
        self.target_x = None
        self.seated = False
        self.sit_texture = make_sit_texture()

    @property
    def arrived(self):
        return self.target_x is None

    @property
    def head(self):
        """Top of his head (for speech bubbles)."""
        return self.x, self.y + (225 - 20) * self.scale

    def walk_to(self, x):
        self.target_x = x

    def sit_at(self, x, y):
        self.target_x = None
        self.movingLeft = self.movingRight = False
        self.x, self.y = x, y
        self.seated = True

    def update(self, delta_time):
        if self.seated:
            return
        if self.target_x is not None:
            # same flags the A / D keys set in samWalk
            self.movingRight = self.x < self.target_x - 2
            self.movingLeft = self.x > self.target_x + 2
            if not (self.movingLeft or self.movingRight):
                self.target_x = None
                self.facingRight = True     # face the table
        super().update(delta_time)

    def draw(self):
        if not self.seated:
            super().draw()
            return
        t = self.sit_texture
        arcade.draw_texture_rect(t, arcade.XYWH(self.x, self.y, t.width * self.scale, t.height * self.scale))

import arcade
from Objects.animationObject import animationObject
import math

class InteractableObject(animationObject):
    def __init__(self, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float, layer: int,
                 rect: arcade.types.Rect, isMouseInteract: bool = True, canDrag: bool = False):
        super().__init__(name, image_path, center_x, center_y, w, h, layer)
        self.isMouseInteract = isMouseInteract
        self.canDrag = canDrag
        self.hitBox = rect

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def interact(self):
        return

    def check_collide_with_point(self, x, y):
        if self.hitBox.left <= x - self.center_x <= self.hitBox.right and self.hitBox.bottom <= y - self.center_y <= self.hitBox.top:
            return True
        return False

    def on_drag(self, x, y, dx, dy):
        self.center_x, self.center_y = x, y

    def update(self, delta):
        return

    def draw(self):
        return

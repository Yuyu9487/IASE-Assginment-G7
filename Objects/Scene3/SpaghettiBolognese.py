from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
import arcade
import Images.img_transform as img_t

class SpaghettiBolognese(InteractableObject):
    def __init__(self, objectManager : ObjectsManager, center_x : float, center_y : float):
        super().__init__("Spaghetti Bolognese", r"Assets/", center_x, center_y, 200, 200, 10, arcade.XYWH(0, 0, 180, 180), False, False)
        self.objectsManager = objectManager

    def interact(self):
        return

    def check_collide_with_object(self, other : arcade.Sprite):
        if self.hit_box.bottom < other.hit_box.top and self.hit_box.left < other.hit_box.right and self.hit_box.top > other.hit_box.bottom and self.hit_box.right > other.hit_box.left:
            return True
        return False

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
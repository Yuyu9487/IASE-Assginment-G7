from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.FoodPart import FoodPart
import arcade
import Images.img_transform as img_t

class Food(InteractableObject):
    def __init__(self, objectManager : ObjectsManager, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float,
                 layer: int, rect: arcade.types.Rect, maxPhase : int):
        super().__init__(name, image_path, center_x, center_y, w, h, layer, rect, False, False)
        self.objectsManager = objectManager

        self.foodPart = None
        self.phase = 0
        self.maxPhase = maxPhase

    def interact(self):
        return

    def check_collide_with_object(self, other : arcade.Sprite):
        if self.hit_box.bottom < other.hit_box.top and self.hit_box.left < other.hit_box.right and self.hit_box.top > other.hit_box.bottom and self.hit_box.right > other.hit_box.left:
            return True
        return False

    def isFinish(self):
        if self.phase >= self.maxPhase and self.foodPart == None:
            return True
        return False

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
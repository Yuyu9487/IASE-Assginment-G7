from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
import arcade
import Images.img_transform as img_t

class FoodPart(InteractableObject):
    def __init__(self, objectManager : ObjectsManager, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float,
                 layer: int, rect: arcade.types.Rect):
        super().__init__(name, image_path, center_x, center_y, w, h, layer, rect, False, False)
        self.objectsManager = objectManager

    def interact(self):
        return

    def eated(self):
        pass

    def on_drag(self, x, y, dx, dy):
        self.center_x, self.center_y = x, y

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
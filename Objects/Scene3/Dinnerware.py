from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
import arcade
import Images.img_transform as img_t
from Objects.Scene3.FoodPart import FoodPart

class Dinnerware(InteractableObject):
    def __init__(self, objectManager : ObjectsManager, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float,
                 layer: int, rect: arcade.types.Rect):
        self.objectsManager = objectManager
        self.foodPiece : FoodPart = None
        super().__init__(name, image_path, center_x, center_y, w, h, layer, rect, True, True)

    def interact(self):
        return

    def hasFoodPiece(self):
        return self.foodPiece is not None

    def setFoodPiece(self, foodPiece):
        self.foodPiece = foodPiece

    def eatFoodPiece(self):
        self.foodPiece.eated()
        self.foodPiece = None

    def on_drag(self, x, y, dx, dy):
        self.position = (x, y)
        if self.hasFoodPiece():
            self.foodPiece.position = (x, y)

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
        if self.foodPiece is not None:
            self.foodPiece.position = self.foodPiece.position

    def draw(self):
        if self.foodPiece is not None:
            arcade.draw_sprite(self.foodPiece)
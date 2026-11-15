import arcade
import Images.img_transform as img_t

from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.FoodPart import FoodPart

class SpaghettiBolognesePiece(FoodPart):
    def __init__(self, objectManager : ObjectsManager, center_x : float, center_y : float):
        super().__init__(objectManager, "Spaghetti Bolognese Piece", r"Assets/foods/Spaghetti_Bolognese_Piece.png", center_x, center_y, 198, 196, 13, arcade.XYWH(0, 0, 198, 196))
        self.objectsManager = objectManager

    def interact(self):
        return

    def on_drag(self, x, y, dx, dy):
        self.center_x, self.center_y = x, y

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
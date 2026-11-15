import arcade
import Images.img_transform as img_t

from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.FoodPart import FoodPart
from Objects.Scene3.Dinnerware import Dinnerware
from Objects.Scene3.SpaghettiBolognesePiece import SpaghettiBolognesePiece

class Food(InteractableObject):
    def __init__(self, objectManager : ObjectsManager, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float,
                 layer: int, rect: arcade.types.Rect, maxPhase : int):
        super().__init__(name, image_path, center_x, center_y, w, h, layer, rect, False, False)
        self.objectsManager = objectManager

        self.phase = 0
        self.maxPhase = maxPhase

    def interact(self):
        return

    # dinnerware take away a part of food
    def progress(self, dinnerware : Dinnerware):
        if not self.isFinish() and self.check_dinnerware(dinnerware):
            dinnerware.setFoodPiece(SpaghettiBolognesePiece(self.objectsManager, 0, 0))
            return

    def check_dinnerware(self, dinnerware):
        if isinstance(dinnerware, Dinnerware) and not dinnerware.hasFoodPiece():
            return True
        return False

    def check_collide_with_object(self, other : InteractableObject):
        if (self.hitBox.bottom + self.center_y < other.hitBox.top + other.center_y
            and self.hitBox.top + self.center_y > other.hitBox.bottom + other.center_y
            and self.hitBox.left + self.center_x < other.hitBox.right + other.center_x
            and self.hitBox.right + self.center_x > other.hitBox.left + other.center_x):
            return True
        return False

    def isFinish(self):
        if self.phase >= self.maxPhase:
            return True
        return False

    def nextPhase(self):
        self.phase +=1

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
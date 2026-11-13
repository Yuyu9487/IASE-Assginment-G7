from Objects.InteractableObject import InteractableObject
from Objects.ObjectsManager import ObjectsManager
import arcade
import Images.img_transform as img_t
import random

class Hammer(InteractableObject):
    def __init__(self, x, y, objectManager : ObjectsManager):
        super().__init__("Spoon", r"Assets/Scene3_Object/Spoon.png", x, y, 100, 100, 4, arcade.XYWH(0, 0, 120, 220), True, True)

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
import arcade
import Images.img_transform as img_t
import random

from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.Dinnerware import Dinnerware

class Fork(Dinnerware):
    def __init__(self, x, y, objectManager : ObjectsManager):
        super().__init__(objectManager, "Spoon", r"Assets/Scene3_Object/Fork.png", x, y, 100, 100, 12, arcade.XYWH(0, 0, 120, 220))

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        super().animation()

    def update(self, delta):
        super().update(delta)
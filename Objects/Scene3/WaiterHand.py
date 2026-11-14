from Objects.ImageObject import ImageObject
from Objects.Scene3.WaiterFinger import WaiterFinger

class WaiterHand(ImageObject):
    def __init__(self, center_x : float, center_y : float):
        super().__init__("Waiter", r"Assets/characters/waiter_hand.png", center_x, center_y, 266, 164, 7)
        self.finger = WaiterFinger(center_x, center_y)
        self.angleOffset = 0.0
        self.fingerOffset = (0.0, 0.0)

    def setFoodPosition(self, food : ImageObject):
        new_x = self.center_x + food.obj_size[0] / 2
        food.position = (new_x, self.center_y)

    def setAngle(self, angle):
        self.angle = angle + self.angleOffset
        self.finger.angle = angle

    def update(self, delta):
        self.finger.position = (self.center_x + self.fingerOffset[0], self.center_y + self.fingerOffset[1])
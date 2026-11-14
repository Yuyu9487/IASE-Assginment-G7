from Objects.ImageObject import ImageObject

class WaiterFinger(ImageObject):
    def __init__(self, center_x : float, center_y : float):
        super().__init__("Waiter", r"Assets/characters/waiter_finger.png", center_x, center_y, 82, 112, 9)
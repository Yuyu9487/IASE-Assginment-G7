import arcade

class Object(arcade.Sprite):
    def __init__(self, x : float, y : float, w : float, h: float):
        self.center_x = x
        self.center_y = y
        self.size = (w, h)

    def draw(self):
        return
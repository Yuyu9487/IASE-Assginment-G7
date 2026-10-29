import arcade

class Object(arcade.Sprite):
    def __init__(self, x : float, y : float, w : float, h: float):
        super().__init__()
        self.center_x = x
        self.center_y = y
        # NOTE: don't use self.size here. In Arcade 3.x, Sprite.size is a real
        # property that changes the sprite's scale, which made every object
        # render at the wrong size once its texture was set.
        self.obj_size = (w, h)

    def draw(self):
        return

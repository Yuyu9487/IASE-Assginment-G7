import arcade

# higher layer display on front
# 0 outside
# 1 outside Items
# 2 restaurant background
# 3 restaurant background items
# 4 restaurant items
# 5 restaurant front items
# 20 player UI

class Object(arcade.Sprite):
    def __init__(self, center_x : float, center_y : float, w: float, h: float, layer: int):
        super().__init__()
        self.center_x = center_x
        self.center_y = center_y
        self.layer = layer
        # NOTE: don't use self.size here. In Arcade 3.x, Sprite.size is a real
        # property that changes the sprite's scale, which made every object
        # render at the wrong size once its texture was set.
        self.obj_size = (w, h)

    def draw(self):
        return

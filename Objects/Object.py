import arcade

# layers example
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
        self.obj_size = (w, h)

    def draw(self):
        return

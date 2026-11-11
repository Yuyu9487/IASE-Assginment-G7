from Objects.ImageObject import ImageObject

class animationObject(ImageObject):
    def __init__(self, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float, layer: int):
        super().__init__(name, image_path, center_x, center_y, w, h, layer)

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        return

    # Arcade 3.x calls sprite.update(delta_time) from SpriteList.update(dt),
    # so update must accept delta_time.
    def update(self, delta):
        return

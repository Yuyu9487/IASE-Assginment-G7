from Objects.ImageObject import ImageObject

class animationObject(ImageObject):
    def __init__(self, name : str, image_path : str, x : float, y : float, w : float, h: float):
        super().__init__(name, image_path, x, y, w, h)

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        return

    # Arcade 3.x calls sprite.update(delta_time) from SpriteList.update(dt),
    # so update must accept delta_time.
    def update(self, delta_time: float = 1 / 60, *args, **kwargs):
        return

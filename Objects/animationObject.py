from Objects.ImageObject import ImageObject

class animationObject(ImageObject):
    def __init__(self, name : str, image_path : str, x : float, y : float, w : float, h: float):
        super().__init__(name, image_path, x, y, w, h)

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        return
    
    def update(self):
        return
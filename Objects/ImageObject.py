import arcade
from Objects.Object import Object
from PIL import Image
import Images.img_transform as img_t

class ImageObject(Object):
    def __init__(self, name : str, image_path : str, x : float, y : float, w : float, h: float):
        super().__init__(x, y, w, h)
        self.name = name
        self.image_path = image_path
        self.image = None

        self.loadTexture()

    def loadTexture(self):
        self.image = img_t.loadImage(self.image_path)
        self.image = img_t.resizeImage(self.image, self.size[0], self.size[1])
        self.texture = img_t.createTexture(self.image, self.name)

    def update(self):
        return
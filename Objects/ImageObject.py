import arcade
from Objects.Object import Object
from PIL import Image
import Images.img_transform as img_t

class ImageObject(Object):
    def __init__(self, name : str, image_path : str, center_x : float, center_y : float, w : float, h: float, layer: int):
        super().__init__(center_x, center_y, w, h, layer)
        self.name = name
        self.image_path = image_path
        self.image = None

        self.loadTexture()

    def loadTexture(self):
        self.image = img_t.loadImage(self.image_path)
        self.image = img_t.resizeImage(self.image, int(self.obj_size[0]), int(self.obj_size[1]))
        self.texture = img_t.createTexture(self.image, self.name)
        self.scale = 1.0   # image is already resized to (w, h), so draw it 1:1

    def update(self, delta):
        return

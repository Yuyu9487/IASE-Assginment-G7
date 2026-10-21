import arcade
from Object import Object
from PIL import Image
import Images.img_transform as img_t

class ImageObject(Object):
    def __init__(self, name : str, image_path : str, x : float, y : float, w : float, h: float):
        super().__init__(x, y, w, h)
        self.name = name
        self.image_path = image_path
        self.image : Image.Image = None
        self.sprite : arcade.Sprite = None
        self.spriteList = arcade.SpriteList()

        self.loadImage()

    def loadImage(self):
        self.image = img_t.loadImage(self.image_path)
        self.image = img_t.resizeImage(self.image, self.w, self.h)
        self.sprite = arcade.Sprite(img_t.createTexture(self.image, self.name))
        self.update()
        self.spriteList.append(self.sprite)

    def update(self):
        self.sprite.center_x = self.x
        self.sprite.center_y = self.y

    def draw(self):
        self.spriteList.draw()
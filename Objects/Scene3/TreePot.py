from Objects.animationObject import animationObject
import Images.img_transform as img_t
import random

class TreePot(animationObject):
    def __init__(self, x, y):
        super().__init__("Tree Pot", r"Assets/Scene3_Object/Scene3_tree_1.png", x, y, 120, 220, 4)
        self.animation_duration = 0.8
        self.current_duration = random.random()

        self.animationIndex = 0
        self.textures = [self.getTexture(r"Assets/Scene3_Object/Scene3_tree_1.png", "1"),
                         self.getTexture(r"Assets/Scene3_Object/Scene3_tree_2.png", "2")]

    def getTexture(self, image_path, name):
        image = img_t.loadImage(image_path)
        image = img_t.resizeImage(image, int(self.obj_size[0]), int(self.obj_size[1]))
        return img_t.createTexture(image, self.name + name)

    def loadTexture(self):
        super().loadTexture()

    def animation(self):
        self.animationIndex +=1
        if self.animationIndex >= len(self.textures):
            self.animationIndex = 0
        self.texture = self.textures[self.animationIndex]

    def update(self, delta):
        self.current_duration += delta
        if self.current_duration > self.animation_duration:
            self.animation()
            self.current_duration = 0.0
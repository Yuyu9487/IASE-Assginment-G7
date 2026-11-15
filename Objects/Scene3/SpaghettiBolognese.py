from Objects.Scene3.Food import Food
from Objects.Scene3.Dinnerware import Dinnerware
from Objects.Scene3.Fork import Fork
from Objects.Scene3.SpaghettiBolognesePiece import SpaghettiBolognesePiece
from Objects.ObjectsManager import ObjectsManager
from Particles.SteamSpawner import SteamSpawner
import arcade
import Images.img_transform as img_t

class SpaghettiBolognese(Food):
    def __init__(self, objectManager : ObjectsManager, center_x : float, center_y : float):
        super().__init__(objectManager, "Spaghetti Bolognese", r"Assets/foods/Spaghetti_Bolognese_1.png", center_x, center_y, 300, 150, 10, arcade.XYWH(0, 0, 220, 100), 3)

        self.textures = [self.getTexture(r"Assets/foods/Spaghetti_Bolognese_1.png", "1"),
                         self.getTexture(r"Assets/foods/Spaghetti_Bolognese_2.png", "2"),
                         self.getTexture(r"Assets/foods/Spaghetti_Bolognese_3.png", "3"),
                         self.getTexture(r"Assets/foods/Spaghetti_Bolognese_4.png", "4")]
        self.steam = SteamSpawner(0.0, 0.0)

    def interact(self):
        return

    def progress(self, dinnerware : Dinnerware):
        if self.check_dinnerware(dinnerware):
            self.nextPhase()
            dinnerware.setFoodPiece(SpaghettiBolognesePiece(self.objectsManager, dinnerware.position[0], dinnerware.position[1]))

    def check_dinnerware(self, dinnerware):
        if isinstance(dinnerware, Fork) and not dinnerware.hasFoodPiece():
            return True
        return False

    def check_collide_with_object(self, other : arcade.Sprite):
        if self.hit_box.bottom < other.hit_box.top and self.hit_box.left < other.hit_box.right and self.hit_box.top > other.hit_box.bottom and self.hit_box.right > other.hit_box.left:
            return True
        return False
    
    def getTexture(self, image_path, name):
        image = img_t.loadImage(image_path)
        image = img_t.resizeImage(image, int(self.obj_size[0]), int(self.obj_size[1]))
        return img_t.createTexture(image, self.name + name)

    def loadTexture(self):
        super().loadTexture()

    def nextPhase(self):
        super().nextPhase()
        if self.phase < len(self.textures):
            self.texture = self.textures[self.phase]

    def update(self, delta):
        self.steam.position = self.position
        self.steam.update(delta)
        if self.isFinish():
            self.steam.stopSpawning()

    def draw(self):
        self.steam.draw()
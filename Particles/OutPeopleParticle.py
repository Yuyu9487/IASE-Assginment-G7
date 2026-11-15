import arcade
import random

from Particles.Particle import Particle
import Images.img_transform as img_t

def loadOutPeopleTexture():
    image = img_t.loadImage(r"Assets/Scene3_Object/outside_people.png")
    image = img_t.resizeImage(image, 100, 360)
    return img_t.createTexture(image, "Outside people")

class OutPeopleParticle(Particle):
    LeftPeople = arcade.Sprite(loadOutPeopleTexture())
    LeftPeople.alpha = 160
    RightPeople = arcade.Sprite(loadOutPeopleTexture())
    RightPeople.alpha = 160
    img_t.flipHorizontal(RightPeople, -1)

    def __init__(self, x : float, y : float, goLeft: bool):
        super().__init__(x, y, 10, 0, 80.0, 1)
        self.x = x
        self.y = y
        self.goLeft = goLeft
        self.speedX = random.randint(40, 70)

    def update(self, dt):
        if self.goLeft:
            self.x -= self.speedX * dt
        else:
            self.x += self.speedX * dt
        self.lifetime -= dt

    def draw(self):
        if self.goLeft:
            self.LeftPeople.position = (self.x, self.y)
            arcade.draw_sprite(self.LeftPeople)
        else:
            self.RightPeople.position = (self.x, self.y)
            arcade.draw_sprite(self.RightPeople)
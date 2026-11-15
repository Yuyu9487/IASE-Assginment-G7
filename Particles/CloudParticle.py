import arcade
import random

from Particles.Particle import Particle

class CloudCircle():
    def __init__(self, x, y, radius, alpha):
        self.x = x
        self.y = y
        self.radius = radius
        self.alpha = alpha

    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, self.radius,
                                  (255, 255, 255, self.alpha))

class CloudParticle(Particle):
    def __init__(self, x, y):
        super().__init__(x, y, 10, 0, 20.0, 1)
        self.x = x
        self.y = y
        self.speedX = random.randint(5, 10)
        self.circles = []

        for i in range(6):
            self.circles.append(
                CloudCircle(random.randint(x - 25, x + 25), random.randint(y - 10, y + 10), random.randint(30, 80), random.randint(75, 125)))

    def update(self, dt):
        self.x -= self.speedX * dt
        self.lifetime -= dt

    def draw(self):
        for circle in self.circles:
            circle.draw()
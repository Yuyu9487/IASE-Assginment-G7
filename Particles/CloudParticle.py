import arcade
import random

from Particles.Particle import Particle

class CloudCircle():
    def __init__(self, x : float, y : float, radius : float, alpha : int):
        self.x = x
        self.y = y
        self.radius = radius
        self.alpha = alpha

    def draw(self, offset):
        arcade.draw_circle_filled(self.x + offset[0], self.y + offset[1], self.radius,
                                  (255, 255, 255, self.alpha))

class CloudParticle(Particle):
    def __init__(self, x : float, y : float):
        super().__init__(x, y, 10, 0, 80.0, 1)
        self.x = x
        self.y = y
        self.speedX = random.randint(10, 20)
        self.circles = []

        for i in range(12):
            self.circles.append(
                CloudCircle(random.randint(-30, 30), random.randint(-20, 10), random.randint(20, 60), 40))

    def update(self, dt):
        self.x -= self.speedX * dt
        self.lifetime -= dt

    def draw(self):
        for circle in self.circles:
            circle.draw((self.x, self.y))
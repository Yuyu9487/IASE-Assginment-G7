import arcade
import random

from Particles.Particle import Particle

class SteamParticle(Particle):
    def __init__(self, x: float, y: float, speedOffset: float):
        super().__init__(x, y, 10, 0, 2.0, 1)
        self.x = x
        self.y = y
        self.speedX = random.uniform(-10, 10) + speedOffset
        self.speedY = random.uniform(25, 45)
        self.radius = random.uniform(3, 7)
        self.alphaOffset = random.randint(0, 50)
        self.alpha = 120 - self.alphaOffset
        self.lifetime = random.uniform(1.5, 2.5)
        self.maxLifetime = self.lifetime

    def update(self, dt):
        self.x += self.speedX * dt
        self.y += self.speedY * dt
        self.lifetime -= dt
        self.radius += 3 * dt
        self.alpha = int(120 * (self.lifetime / self.maxLifetime)) - self.alphaOffset

    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, self.radius, (255, 255, 255, max(0, self.alpha)))
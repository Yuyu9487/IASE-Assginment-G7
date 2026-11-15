import arcade
import random
import math

from Objects.Object import Object

class ParticleSpawner(Object):
    def __init__(self, x, y, layer):
        super().__init__(x, y, 0, 0, layer)
        self.texture = arcade.Texture.create_empty("empty", (1,1))
        self.particles = []
        self.x = x
        self.y = y

    def update(self, dt):
        for particle in self.particles:
            particle.update(dt)
        self.particles = [p for p in self.particles if not p.is_dead]

    def draw(self):
        for particle in self.particles:
            particle.draw()
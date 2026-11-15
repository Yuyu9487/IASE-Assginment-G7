import arcade
import random
import math

from Objects.Object import Object

class ParticleSpawner(Object):
    def __init__(self, center_x : float, center_y : float, layer):
        super().__init__(center_x, center_y, 0, 0, layer)
        self.texture = arcade.Texture.create_empty("empty", (1,1))
        self.particles = []

    def update(self, dt):
        for particle in self.particles:
            particle.update(dt)
        self.particles = [p for p in self.particles if not p.is_dead]

    def draw(self):
        for particle in self.particles:
            particle.draw()
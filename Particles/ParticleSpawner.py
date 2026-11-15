import arcade
import random
import math

from Objects.Object import Object

class ParticleSpawner(Object):
    def __init__(self, x, y):
        super().__init__(x, y, 0, 0, 1)
        self.particles = []
        self.x = x
        self.y = y

    def update(self, dt):
        for particle in self.particles:
            if particle.is_dead():
                self.particles.remove(particle)
            else:
                particle.update(dt)

    def draw(self):
        for particle in self.particles:
            particle.draw()
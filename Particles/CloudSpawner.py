import arcade
import random

from Particles.ParticleSpawner import ParticleSpawner
from Particles.CloudParticle import CloudParticle

class CloudSpawner(ParticleSpawner):
    def __init__(self, x, y):
        super().__init__(x, y, 1)
        self.spawnDuration = 0.0
        self.particles = []

    def update(self, dt):
        super().update(dt)
        self.spawnDuration -= dt
        if self.spawnDuration <= 0:
            self.spawnDuration = float(random.randint(4, 8))
            self.particles.append(CloudParticle(self.x, self.y))

    def draw(self):
        super().draw()
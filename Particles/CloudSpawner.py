import arcade
import random

from Particles.ParticleSpawner import ParticleSpawner
from Particles.CloudParticle import CloudParticle

class CloudSpawner(ParticleSpawner):
    def __init__(self, center_x : float, center_y : float):
        super().__init__(center_x, center_y, 1)
        self.spawnDuration = 0.0
        self.particles = []

    def update(self, dt):
        super().update(dt)
        self.spawnDuration -= dt
        if self.spawnDuration <= 0:
            self.spawnDuration = random.uniform(4, 8)
            self.particles.append(CloudParticle(self.center_x, self.center_y))

    def draw(self):
        super().draw()
import arcade
import random

from Particles.ParticleSpawner import ParticleSpawner
from Particles.OutPeopleParticle import OutPeopleParticle

class OutPeopleSpawner(ParticleSpawner):
    def __init__(self, center_x : float, center_y : float, w):
        super().__init__(center_x, center_y, 1)
        self.w = w
        self.spawnDuration = 0.0
        self.particles = []

    def update(self, dt):
        super().update(dt)
        self.spawnDuration -= dt
        if self.spawnDuration <= 0:
            self.spawnDuration = float(random.randint(6, 12))
            if random.randint(0, 1) == 0:
                self.particles.append(OutPeopleParticle(self.center_x + self.w/2, self.center_y, True))
            else:
                self.particles.append(OutPeopleParticle(self.center_x - self.w/2, self.center_y, False))

    def draw(self):
        super().draw()
import random

from Particles.ParticleSpawner import ParticleSpawner
from Particles.SteamParticle import SteamParticle

class SteamSpawner(ParticleSpawner):
    def __init__(self, center_x : float, center_y : float):
        super().__init__(center_x, center_y, 0)
        self.spawnDuration = 0.0
        self.speedOffset = 0.0
        self.left = True
        self.end = False

    def stopSpawning(self):
        self.end = True

    def update(self, dt):
        super().update(dt)

        if self.end:
            return
        self.spawnDuration -= dt
        if self.left:
            if self.speedOffset < -20.0:
                self.left = not self.left
            self.speedOffset -= 5 * dt
        else:
            if self.speedOffset > 20.0:
                self.left = not self.left
            self.speedOffset += 5 * dt
        if self.spawnDuration <= 0:
            self.spawnDuration = random.uniform(0.05, 0.15)
            self.particles.append(SteamParticle(self.center_x + random.uniform(-15, 15), self.center_y, self.speedOffset))

    def draw(self):
        super().draw()
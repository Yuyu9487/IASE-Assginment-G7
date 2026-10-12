import arcade

class Particle():
    def __init__(self, x, y, lifeTime):
        self.x = x
        self.y = y
        self.lifeTime = lifeTime
        self.age = 0.0

    def update(self, dt):
        self.age += dt

    @property
    def is_dead(self):
        return self.age >= self.lifeTime
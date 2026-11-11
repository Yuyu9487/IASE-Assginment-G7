
import arcade
import random
import math


class Particle:
    def __init__(self, x, y, speedX, speedY, lifetime, scale):
        self.x = x
        self.y = y
        self.speedX = speedX
        self.speedY = speedY
        self.lifetime = lifetime
        self.maxLifetime = lifetime
        self.scale = scale

    def update(self, dt):
        self.x += self.speedX * dt
        self.y += self.speedY * dt
        self.lifetime -= dt

    @property
    def is_dead(self):
        return self.lifetime <= 0


class SmokeParticle(Particle):
    def __init__(self, x, y, speedX, speedY, lifetime, scale):
        super().__init__(x, y, speedX, speedY, lifetime, scale)

    def draw(self):
        # Fade away as lifetime decreases
        alpha = int(255 * max(0, self.lifetime) / self.maxLifetime)

        arcade.draw_circle_filled(
            self.x,
            self.y,
            self.scale,
            arcade.types.Color(190, 190, 190, alpha)
        )


class ShineParticle(Particle):
    def __init__(self, x, y, speedX, speedY, lifetime, scale):
        super().__init__(x, y, speedX, speedY, lifetime, scale)

        self.rotation = random.randint(0, 360)
        self.rotationSpeed = random.randint(-180, 180)

    def update(self, dt):
        super().update(dt)

        self.rotation += self.rotationSpeed * dt

    def draw(self):
        # Fade and shrink over time
        progress = max(0, self.lifetime / self.maxLifetime)
        size = self.scale * progress
        alpha = int(255 * progress)

        color = arcade.types.Color(255, 235, 130, alpha)

        # Four-point star
        angle = math.radians(self.rotation)

        arcade.draw_line(
            self.x - math.cos(angle) * size,
            self.y - math.sin(angle) * size,
            self.x + math.cos(angle) * size,
            self.y + math.sin(angle) * size,
            color,
            3
        )

        arcade.draw_line(
            self.x + math.sin(angle) * size,
            self.y - math.cos(angle) * size,
            self.x - math.sin(angle) * size,
            self.y + math.cos(angle) * size,
            color,
            3
        )

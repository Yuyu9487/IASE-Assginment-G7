
import arcade
import random
import math


class Particle:
    def __init__(self, x : float, y : float, speedX, speedY, lifetime, scale):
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
        #Fade away as lifetime decreases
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

    def update(self, dt):
        super().update(dt)
        self.rotation += 180 * dt

    def draw(self):
        #Shrink and fade
        progress = max(0, self.lifetime / self.maxLifetime)
        size = self.scale * progress
        alpha = int(255 * progress)

        color = arcade.types.Color(255, 235, 130, alpha)

        #Two rectangles forming a sparkle
        arcade.draw_rect_filled(
            arcade.XYWH(self.x, self.y, size, 3),
            color,
            tilt_angle=self.rotation
        )

        arcade.draw_rect_filled(
            arcade.XYWH(self.x, self.y, size, 3),
            color,
            tilt_angle=self.rotation + 90
        )


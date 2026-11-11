
import arcade
import random
import Images.img_transform as img_t

from Objects.InteractableObject import InteractableObject
from Particles.Particle import SmokeParticle
from Objects.Sound import Sound
from SoundManager import SoundManager

arcade.load_font(r"Assets\fonts\LowresPixel-Regular.otf")

COFFEE = arcade.types.Color(104, 71, 53)
CREAM = arcade.types.Color(255, 241, 214)


class KickInteraction(InteractableObject):
    def __init__(self, name, image_path, x, y,player, sound=SoundManager.kick, interactionRange=100,scale=1.0):
        self.imageScale = scale
        texture = arcade.load_texture(image_path)
        w = texture.width
        h = texture.height
        super().__init__(
            name, image_path, x, y, w, h, 1,
            arcade.XYWH(0, 0, w,h),
            isMouseInteract=False
        )

        self.player = player
        self.sound = sound
        self.interactionRange = interactionRange

        self.isNearby = False
        self.isFlying = False
        self.isGone = False

        self.velocityX = 0
        self.velocityY = 0
        self.gravity = -1000
        self.rotationSpeed = 0

        self.smoke = []
        self.smokeTimer = 0

    def loadTexture(self):
        self.image = img_t.loadImage(self.image_path)
        self.texture = img_t.createTexture(self.image, self.name)
        self.scale = self.imageScale

    def update(self, dt):
        # Check distance from Sam
        distanceX = abs(self.center_x - self.player.x)
        distanceY = abs(self.center_y - self.player.y)

        self.isNearby = (
            distanceX < self.interactionRange
            and distanceY < self.interactionRange
            and not self.isFlying
            and not self.isGone
        )

        # Darken selected object
        if self.isNearby:
            self.color = (160, 160, 160)
        else:
            self.color = (255, 255, 255)

        # Flying animation
        if self.isFlying:
            self.center_x += self.velocityX * dt
            self.center_y += self.velocityY * dt
            self.velocityY += self.gravity * dt
            self.angle += self.rotationSpeed * dt

            # Generate smoke
            self.smokeTimer += dt

            if self.smokeTimer >= 0.001:
                self.createSmoke()
                self.smokeTimer = 0

            # Object leaves the map
            if (self.center_x < -100 or self.center_x > 2100
                    or self.center_y < -100 or self.center_y > 1000):
                self.isGone = True
                self.isFlying = False
                self.alpha = 0

        # Update existing smoke
        for particle in self.smoke[:]:
            particle.update(dt)

            if particle.is_dead:
                self.smoke.remove(particle)

    def interact(self):
        if not self.isNearby:
            return

        if self.sound:
            Sound.play(self.sound)

        self.kick()

    def kick(self):
        if self.center_x >= self.player.x:
            direction = 1
        else:
            direction = -1

        self.velocityX = 700 * direction
        self.velocityY = 800
        self.rotationSpeed = -720 * direction

        self.isFlying = True
        self.isNearby = False

        # Initial smoke burst
        for i in range(15):
            self.createSmoke()

    def createSmoke(self):
        particle = SmokeParticle(
            self.center_x + random.randint(-45, 45),
            self.center_y - self.height / 2,
            random.randint(-80, 80),
            random.randint(20, 120),
            1.0,
            random.randint(8, 20)
        )

        self.smoke.append(particle)

    def drawEffects(self):
        # Smoke
        for particle in self.smoke:
            particle.draw()

        # Interaction prompt
        if self.isNearby:
            x = self.center_x
            y = self.center_y + self.height / 2 + 25

            arcade.draw_lbwh_rectangle_filled(
                x - 68, y - 18, 136, 36, COFFEE
            )

            arcade.draw_lbwh_rectangle_filled(
                x - 65, y - 15, 130, 30, CREAM
            )

            arcade.draw_text(
                "[ E ] to Kick",
                x, y, COFFEE, 11,
                font_name="Lower Pixel",
                anchor_x="center",
                anchor_y="center"
            )

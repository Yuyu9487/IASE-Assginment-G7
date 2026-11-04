
import arcade
import random

from Objects.Sound import Sound
from SoundManager import SoundManager

arcade.load_font(r"Assets\fonts\LowresPixel-Regular.otf")


class Interactable:
    def __init__(self, texture, x, y, scale=1.0,interactionType="kick", sound=SoundManager.kick,interactionRange=100, onInteract=None):
        self.texture = arcade.load_texture(texture)
        self.x = x
        self.y = y
        self.scale = scale

        self.width = self.texture.width * scale
        self.height = self.texture.height * scale

        self.interactionType = interactionType
        self.sound = sound
        self.interactionRange = interactionRange
        self.onInteract = onInteract

        self.isNearby = False
        self.isFlying = False
        self.isGone = False

        #Kick animation
        self.velocityX = 0
        self.velocityY = 0
        self.gravity = -1000
        self.rotation = 0
        self.rotationSpeed = 0

        #Smoke
        self.smoke = []
        self.smokeTimer = 0

        self.promptFont = "Lower Pixel"
        self.creamColor = arcade.types.Color(250, 235, 205, 255)
        self.coffeeColor = arcade.types.Color(90, 55, 35, 255)
        self.darkColor = arcade.types.Color(160, 160, 160, 255)

    def update(self, dt, samX, samY):
        #Check if Sam is close enough
        distanceX = abs(self.x - samX)
        distanceY = abs(self.y - samY)

        #x and y must be close enough, and the object cant be flying or already gone
        self.isNearby = (distanceX < self.interactionRange and distanceY < self.interactionRange and not self.isFlying and not self.isGone)

        #Move object after being kicked
        if self.isFlying:
            self.x += self.velocityX * dt
            self.y += self.velocityY * dt
            self.velocityY += self.gravity * dt #slows speed of y
            self.rotation += self.rotationSpeed * dt

            #Create smoke while flying
            self.smokeTimer += dt
            if self.smokeTimer >= 0.001:
                self.createSmoke()
                self.smokeTimer = 0

            #Remove object when it leaves the map
            if self.x < -100 or self.x > 2100 or self.y < -100 or self.y > 1000:
                self.isGone = True
                self.isFlying = False

        #Update smoke particles
        for particle in self.smoke[:]:
            particle[0] += particle[2] * dt #x +speedX *dt
            particle[1] += particle[3] * dt
            particle[4] -= dt #-lifetime

            if particle[4] <= 0:
                self.smoke.remove(particle)

    def interact(self, samX):
        if not self.isNearby:
            return

        if self.sound:
            Sound.play(self.sound)

        if self.interactionType == "kick":
            self.kick(samX)

        elif self.interactionType == "person":
            if self.onInteract:
                self.onInteract()

    def kick(self, samX):
        # Kick away from Sam
        if self.x >= samX:
            direction = 1
        else:
            direction = -1

        self.velocityX = 700 * direction
        self.velocityY = 800
        self.rotationSpeed = -720 * direction

        self.isFlying = True
        self.isNearby = False

        #Initial smoke burst
        for i in range(15):
            self.createSmoke()

    def createSmoke(self):
        # Particle = [x, y, speedX, speedY, lifetime, size]
        particle = [
            self.x + random.randint(-45, 45), #more spread out
            self.y - self.height / 2, #starts from bottom
            random.randint(-80, 80),
            random.randint(20, 120),
            1.0, random.randint(8,20)
        ]

        self.smoke.append(particle)

    def draw(self):

        # Draw smoke
        for particle in self.smoke:
            arcade.draw_circle_filled(
                particle[0],
                particle[1],
                particle[5], #random smoke size
                arcade.types.Color(190, 190, 190, 255*particle[4]) #simulate smoke disappearing
            )

        if self.isGone:
            return

        color = arcade.color.WHITE

        if self.isNearby:
            color = self.darkColor

        arcade.draw_texture_rect(
            self.texture,
            arcade.XYWH(self.x, self.y, self.width, self.height),
            color=color,
            angle=self.rotation
        )

        if self.isNearby:
            if self.interactionType == "kick":
                action = "Kick"
            else:
                action = "Interact"

            promptX = self.x
            promptY = self.y + self.height/2 + 25

            arcade.draw_lbwh_rectangle_filled(
                promptX -68,
                promptY -18,
                136,
                36,
                self.coffeeColor
            )

            arcade.draw_lbwh_rectangle_filled(
                promptX -65,
                promptY -15,
                130,
                30,
                self.creamColor
            )

            arcade.draw_text(
                "[ E ] to " + action,
                promptX,
                promptY,
                self.coffeeColor,
                15,
                font_name=self.promptFont,
                anchor_x="center",
                anchor_y="center"
            )

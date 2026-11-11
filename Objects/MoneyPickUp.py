
import arcade
import math
import random
import BaseView

from UIComponents.CharacterDialog import Dialogue
from SoundManager import SoundManager
from Objects.Sound import Sound

from Objects.PersonInteraction import PersonInteraction
from Particles.Particle import ShineParticle

COFFEE = arcade.types.Color(104, 71, 53)
CREAM = arcade.types.Color(255, 241, 214)


class MoneyPickup(PersonInteraction):
    def __init__(self, name, x, y, layer, player, dialogueBox, amount=5, imagePath=r"Assets\Scene1_Object\money.png",coinSize=1):
        self.amount = amount
        temp = amount
        self.coinSize = coinSize
        while temp >0:
            self.coinSize += 0.1
            temp -=5
        super().__init__(
            name,
            imagePath,
            x, y, layer, player,
            sound=None,
            interactionRange=50,
            scale=0.05 * self.coinSize
        )
        self.name=name
        self.dialogueBox = dialogueBox
        self.startY = y
        self.center_y = self.startY
        self.timer = 0

        self.shineTimer = 0
        self.shines = []

    def update(self, dt):
        self.timer += dt

        # Hover up and down
        self.center_y = self.startY + math.sin(self.timer * 3) * 8

        # Update proximity
        super().update(dt)

        # Generate shining particles
        self.shineTimer += dt

        if self.shineTimer >= 0.2:
            self.createShine()
            self.shineTimer = 0

        # Update existing particles
        for particle in self.shines[:]:
            particle.update(dt)

            if particle.is_dead:
                self.shines.remove(particle)

    def createShine(self):
        particle = ShineParticle(
            self.center_x + random.randint(-30, 30),
            self.center_y + random.randint(-30, 30),
            random.randint(-10, 10),
            random.randint(10, 30),
            0.5,
            random.randint(8, 16)
        )

        self.shines.append(particle)

    def interact(self):
        if not self.isNearby:
            return
        if self.name == "Money":
            Sound.play(SoundManager.coin)
            BaseView.BaseView.MONEY += self.amount
        elif self.name == "Purse":
            Sound.play(SoundManager.found)
            self.dialogueBox.addDialog(Dialogue("This must be the purse that gentleman lost, I should return this to him!",name="Sam",sound=SoundManager.sam))
            BaseView.BaseView.FOUND = True
        #Remove collected money
        self.remove_from_sprite_lists()
        self.isNearby = False

    def drawEffects(self):
        for particle in self.shines:
            particle.draw()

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
                "[ E ] Pick Up",
                x, y, COFFEE, 11,
                font_name="Lower Pixel",
                anchor_x="center",
                anchor_y="center"
            )

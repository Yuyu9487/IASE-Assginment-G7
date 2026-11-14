
import arcade
import math
import random
import BaseView

from UIComponents.CharacterDialog import Dialogue
from SoundManager import SoundManager
from Objects.Sound import Sound

from Objects.Scene1.PersonInteraction import PersonInteraction
from Particles.Particle import ShineParticle

COFFEE = arcade.types.Color(104, 71, 53)
CREAM = arcade.types.Color(255, 241, 214)


class PickUp(PersonInteraction):
    def __init__(self, name, x, y, layer, player, dialogueBox,velocity_X=None, amount=5, imagePath=r"Assets\Scene1_Object\money.png",coinSize=1):
        if name == "Purse":
            imagePath = r"Assets\Scene1_Object\purse.png"
            self.itemSize = 10
        else:
            self.amount = amount
            temp = amount
            self.itemSize = coinSize
            while temp >0:
                self.itemSize += 0.1
                temp -=5
        super().__init__(name,imagePath,x, y, layer, player,sound=None,interactionRange=50,scale=0.03 * self.itemSize)
        self.name=name
        self.dialogueBox = dialogueBox
        self.startY = y
        self.center_y = self.startY

        self.timer = 0
        self.shineTimer = 0
        self.shines = []

        #Money flying animation
        self.isFlying = True
        if velocity_X is None:
            self.velocityX = random.randint(50,100)
            if x <= player.x:
                self.velocityX = -self.velocityX
        else: 
            self.velocityX = velocity_X
        
        self.velocityY = random.randint(200,250)
        self.gravity = -900

    def update(self, dt):
        if self.isFlying:
            #Move money in an arc
            self.center_x += self.velocityX * dt
            self.center_y += self.velocityY * dt
            self.velocityY += self.gravity * dt

            #Invisible walls - keep money inside the map
            self.center_x = min(self.center_x, 1900)

            #Stop falling when money reaches the ground
            if self.center_y <= self.startY:
                self.center_y = self.startY
                self.isFlying = False

        else:
            #Hover after landing
            self.timer += dt
            self.center_y = self.startY + math.sin(self.timer * 3) * 8

        #Update proximity
        super().update(dt)
        self.isNearby = self.isNearby and not self.isFlying

        self.shineTimer += dt

        if self.shineTimer >= 0.1:
            self.createShine()
            self.shineTimer = 0

        #Update existing particles
        for particle in self.shines[:]:
            particle.update(dt)

            if particle.is_dead:
                self.shines.remove(particle)

    def createShine(self):
        particle = ShineParticle(
            self.center_x + random.randint(-30, 30),
            self.center_y + random.randint(-30, 30),
            random.randint(-20, 20),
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

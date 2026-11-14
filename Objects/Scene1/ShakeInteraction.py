
import arcade
import random

from Objects.Scene1.KickInteraction import KickInteraction
from Objects.Scene1.PickUp import PickUp
from Objects.Sound import Sound
from SoundManager import SoundManager


class ShakeInteraction(KickInteraction):
    def __init__(self, name, image_path, x, y, player, dialogueBox,objectManager, maxShakes=5, sound=SoundManager.shaking,interactionRange=100, scale=1.0):

        super().__init__(name, image_path, x, y,player, dialogueBox, objectManager,sound=sound,interactionRange=interactionRange,scale=scale)

        self.prompt = "[ E ] to Shake"

        #Shake settings
        self.maxShakes = maxShakes
        self.shakeCount = 0
        self.shakeTimer = 0
        self.shakeDuration = 0.2
        self.originalX = x
        self.isShaking = False

        #Flying settings
        self.velocityY = 500
        self.rotationSpeed = 720

    def update(self, dt):
        #Use kick class proximity and smoke logic
        super().update(dt)

        #Prevent interacting while shaking
        if self.isShaking:
            self.isNearby = False
            self.color = (255, 255, 255)

            self.shakeTimer += dt

            if int(self.shakeTimer / 0.01) % 2 == 0:
                self.center_x = self.originalX - 10
            else:
                self.center_x = self.originalX + 10

            if self.shakeTimer >= self.shakeDuration:
                self.center_x = self.originalX
                self.isShaking = False

                velocityX = random.randint(-100, 100)
                money = PickUp("Money",self.center_x, 175, 2,self.player, self.dialogueBox,velocity_X=velocityX,amount=5)
                self.objectsManager.interactable_objects.append(money)

                if self.shakeCount >= self.maxShakes:
                    self.explode()

        #Disable interaction after launching
        if self.isFlying or self.isGone:
            self.isNearby = False

    def interact(self):
        #Prevent overlapping shakes
        if (not self.isNearby or self.isShaking or self.isFlying or self.isGone):
            return

        if self.sound:
            Sound.play(self.sound)

        self.shakeCount += 1
        self.isShaking = True
        self.shakeTimer = 0

        self.isNearby = False

    def explode(self):
        self.isShaking = False
        self.isFlying = True
        self.isNearby = False

        self.center_x = self.originalX

        #Fly directly upwards
        self.velocityX = 0
        self.velocityY = 500
        self.gravity = 0
        self.rotationSpeed = 720

        Sound.play(SoundManager.explode)

        for i in range(20):
            self.createSmoke()
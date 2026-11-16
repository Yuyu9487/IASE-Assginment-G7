import arcade
from SoundManager import SoundManager
from Objects.Sound import Sound
import math

class Police:
    def __init__(self, asset_folder):
        self.car = arcade.load_texture(str(asset_folder/'police car.PNG'))
        self.catch = arcade.load_texture(str(asset_folder/'police_catch.PNG'))
        self.jail = arcade.load_texture(str(asset_folder/'jail.PNG'))
        self.showPolice = False
        self.policeX = 0
        self.policeY = 0
        self.policeSpeed = 120
        self.policeDialogueShown = False
        self.showArrest = False
        self.showJail = False
        self.arrestX = 650
        self.arrestY = 0
        self.arrestAngle = 0
        self.arrestSpeed = 500
        self.arrestRotateSpeed = 720
        self.arrestTargetX = 262
        self.arrestStage = 0
        self.arrestTimer = 0
        self.arrestDuration = 2.0

        # arrest zoom effect
        self.arrestScale = 1.0
        self.zoomStart = 0.3
        self.zoomDuration = 0.5

        self.cashierTargetX = 150
        self.cashierOriginalX = 450
        self.cashierSpeed = 250
        self.cashierReturnSpeed = 400

    def start_car(self):
        self.policeX = -80
        self.policeY = 0
        self.showPolice = True
        SoundManager.police_siren.play()

    def start_arrest(self):
        self.showArrest = True
        self.arrestX = 650
        self.arrestStage = 0
        self.arrestTimer = 0
        self.arrestAngle = 0
        self.arrestScale = 1.0
        SoundManager.moving.play()

    def update(self, dt, cashier):
        if self.showPolice:
            self.policeX += self.policeSpeed * dt
            if self.policeX >= 230:
                self.showPolice = False
                if not self.policeDialogueShown:
                    self.policeDialogueShown = True
                    return 'dialogue'
        if not self.showArrest:
            return None
        if self.arrestStage == 0:
            if cashier.center_x > self.cashierTargetX:
                cashier.center_x = max(self.cashierTargetX, cashier.center_x-self.cashierSpeed*dt)
            # move left, then move right
            self.arrestX -= self.arrestSpeed * dt
            self.arrestAngle += self.arrestRotateSpeed * dt
            if self.arrestX <= self.arrestTargetX:
                self.arrestX = self.arrestTargetX
                self.arrestAngle = 0
                self.arrestStage = 1
                self.arrestTimer = 0

        elif self.arrestStage == 1:
            # control when ends and when starts
            self.arrestTimer += dt

            if self.arrestTimer < self.zoomStart:
                # original size
                self.arrestScale = 1.0

            elif self.arrestTimer < self.zoomStart + self.zoomDuration:
                # PLAK! Instantly become bigger
                self.arrestScale = 1.8

            else:
                # instantly return to original size
                self.arrestScale = 1.0

            if self.arrestTimer >= self.arrestDuration:
                self.arrestStage = 2
                self.arrestScale = 1.0

        # exit
        elif self.arrestStage == 2:
            self.arrestX += self.arrestSpeed * dt
            self.arrestAngle -= self.arrestRotateSpeed * dt
            if cashier.center_x < self.cashierOriginalX:
                cashier.center_x = min(self.cashierOriginalX,
                                       cashier.center_x+self.cashierReturnSpeed*dt)
                SoundManager.moving.play()  # repeat run in update, boolean flag
                # police moved, cashier back
            if self.arrestX >= 900 and cashier.center_x >= self.cashierOriginalX:
                Sound.stop_bgm()
                self.showArrest = False
                self.showJail = True
                SoundManager.no.play()
                return 'jail'
        return None

    def draw_car(self, window):
        if self.showPolice:
            # limit the visible area
            old_scissor = window.ctx.scissor
            window.ctx.scissor = (5, 220, 225, 170)
            try:
                arcade.draw_texture_rect(self.car,
                                         arcade.LBWH(self.policeX, self.policeY, 900, 500))
            # restore ori scissor setting
            finally:
                window.ctx.scissor = old_scissor

    def draw_front(self):
        if self.showArrest:
            original_width = 376
            original_height = 500

            # instant scaling without moving the center
            width = original_width * self.arrestScale
            height = original_height * self.arrestScale

            center_x = self.arrestX + original_width / 2
            center_y = self.arrestY + original_height / 2
            # fix position.
            arcade.draw_texture_rect(
                self.catch,
                arcade.XYWH(
                    center_x,
                    center_y,
                    width,
                    height
                ),
                angle=self.arrestAngle
            )

        if self.showJail:
            arcade.draw_texture_rect(
                self.jail,
                arcade.LBWH(0, 0, 900, 500)
            )


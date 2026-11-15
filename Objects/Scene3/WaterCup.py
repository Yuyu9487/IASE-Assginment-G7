import arcade
import math
import random

from Objects.Scene3.Food import Food
from Objects.ObjectsManager import ObjectsManager

class WaterCup(Food):
    def __init__(self, objectManager: ObjectsManager, center_x: float, center_y: float, color):
        super().__init__(objectManager, "Water Cup", "", center_x, center_y, 100, 160, 10, arcade.XYWH(0, 0, 90, 150), 5)
        self.glassWidth = 80
        self.glassHeight = 140
        self.waterColor = (color[0], color[1], color[2], 160)
        self.waterHeight = 0.0

        self.waveAmplitude = 2.0
        self.waveFrequency = 0.12
        self.waveSpeed = 3.0
        self.waveTime = 0.0

        self.dragIntensity = 0.0
        self.isDragging = False
        self.isMouseInteract = True
        self.canDrag = True

    def loadTexture(self):
        self.texture = arcade.Texture.create_empty("empty", (1,1))

    def interact(self):
        pass

    def progress(self, dinnerware):
        self.nextPhase()
        pass

    def nextPhase(self):
        super().nextPhase()

    def update(self, delta):
        self.waterHeight = self.glassHeight * (1 - self.phase / self.maxPhase)
        self.waveTime += delta * self.waveSpeed

        # Recover wave intensity when not dragging
        if not self.isDragging:
            self.dragIntensity = max(0, self.dragIntensity - 30 * delta)

        # Update wave amplitude
        self.waveAmplitude = 2.0 + self.dragIntensity

        self.isDragging = False

    def on_drag(self, x, y, dx, dy):
        super().on_drag(x, y, dx, dy)

        # Increase wave intensity according to dragging speed
        dragSpeed = math.sqrt(dx ** 2 + dy ** 2)

        self.dragIntensity += dragSpeed * 0.08
        self.dragIntensity = min(self.dragIntensity, 20)

        self.isDragging = True

    def draw(self):
        x = self.center_x
        y = self.center_y

        halfWidth = self.glassWidth / 2
        halfHeight = self.glassHeight / 2

        left = x - halfWidth
        right = x + halfWidth
        bottom = y - halfHeight
        top = y + halfHeight

        # Draw glass in back
        arcade.draw_rect_filled(arcade.XYWH(x, y, self.glassWidth, self.glassHeight), (220, 240, 255, 40))

        waterTop = bottom + self.waterHeight

        if self.waterHeight > 0:
            points = []
            segments = 30
            for i in range(segments + 1):
                px = left + (self.glassWidth / segments) * i
                # Normalize horizontal position
                relativeX = (px - left) / self.glassWidth
                # Wave calculation
                wave = math.sin(relativeX * math.pi * 4 - self.waveTime) * self.waveAmplitude
                wave += math.sin(relativeX * math.pi * 7 + self.waveTime * 1.5) * (self.waveAmplitude * 0.3)
                py = waterTop + wave
                points.append((px, py))

            # Complete polygon
            points.append((right, bottom))
            points.append((left, bottom))
            # Draw water
            arcade.draw_polygon_filled(points, self.waterColor)

        # Draw glass in front
        arcade.draw_rect_outline(arcade.XYWH(x, y, self.glassWidth, self.glassHeight), (220, 240, 255, 200), 3)
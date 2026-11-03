import arcade
import arcade.gui
import BaseView
from UIComponents.CharacterDialog import DialogBox
from UIComponents.CharacterDialog import Dialogue
from UIComponents.Pause import Pause
from SoundManager import SoundManager
from Objects.samWalk import samWalk

class Scene1b(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        self.pauseMenu = Pause(self.ui_manager)
        self.dialogueBox = DialogBox()
        self.sam = samWalk(135,175,0.4)

        self.mapWidth = 2000
        self.mapHeight = 500

        self.cameraSpeed = 5.0
        self.bgSpeed = 0.3
        self.camera.projection = arcade.LRBT( #manually set the world projection, overriding baseview
            -self.WORLD_W / 2,self.WORLD_W / 2,
            -self.WORLD_H / 2,self.WORLD_H / 2
        )
        self.camera.position = (450, 250)

        # Background camera
        self.bgCamera = arcade.Camera2D()
        self.bgCamera.projection = arcade.LRBT(
            -self.WORLD_W / 2,self.WORLD_W / 2,
            -self.WORLD_H / 2,self.WORLD_H / 2
        )
        self.bgCamera.position = (450, 250)

        self.street = arcade.load_texture(r"Assets\scenes\Street.png")
        self.streetbg = arcade.load_texture(r"Assets\scenes\Streetbg.png")

    def on_show_view(self):
        super().on_show_view()
        self.bgCamera.viewport = self.camera.viewport

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        if not self.pauseMenu.visible:
            self.dialogueBox.update(dt)
            self.sam.update(dt)

            halfSamWidth = self.sam.currentTexture.width * self.sam.scale / 2
            halfSamHeight = self.sam.currentTexture.height * self.sam.scale / 2

            self.sam.x = max(
                halfSamWidth,
                min(self.sam.x, self.mapWidth - halfSamWidth)
            )

            self.sam.y = max(
                halfSamHeight,
                min(self.sam.y, self.mapHeight - halfSamHeight)
            )

            self.update_camera(dt)
        else:
            self.pauseMenu.update(dt)

    def update_camera(self, dt):
        halfWidth = self.WORLD_W / 2
        halfHeight = self.WORLD_H / 2

        # Main camera follows Sam within map boundaries
        targetX = max(
            halfWidth,
            min(self.sam.x, self.mapWidth - halfWidth)
        )

        targetY = max(
            halfHeight,
            min(self.sam.y, self.mapHeight - halfHeight)
        )

        # Smooth movement
        currentX, currentY = self.camera.position
        smooth = min(1.0, self.cameraSpeed * dt)

        self.camera.position = (
            currentX + (targetX - currentX) * smooth,
            currentY + (targetY - currentY) * smooth
        )

        # Background moves at 30% of main camera speed
        cameraX, cameraY = self.camera.position

        self.bgCamera.position = (
            halfWidth + (cameraX - halfWidth) * self.bgSpeed,
            cameraY
        )
    
    def on_draw(self):
        super().on_draw()
        self.bgCamera.use()
        arcade.draw_texture_rect(
            self.streetbg,
            arcade.XYWH( #1230x500 is the resolution of streetbg
                615,
                250,
                1230,
                500
            )
        )

        self.camera.use()
        arcade.draw_texture_rect(
            self.street,
            arcade.XYWH(
                self.mapWidth / 2,
                self.mapHeight / 2,
                self.mapWidth,
                self.mapHeight
            )
        )

        self.sam.draw()
       
        self.window.default_camera.use()
        self.dialogueBox.draw()
        self.pauseMenu.draw()
        self.ui_manager.draw()
        
    def on_key_press(self, key, modifiers):
        if not self.pauseMenu.visible:
            self.dialogueBox.on_key_press(key,modifiers)
            self.sam.on_key_press(key)
        self.pauseMenu.on_key_press(key,modifiers)
    
    def on_key_release(self, key, modifiers):
        self.sam.on_key_release(key)

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene1b(arcade.csscolor.LIGHT_PINK))
    arcade.run()
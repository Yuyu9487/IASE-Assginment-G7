import arcade
import BaseView

from UIComponents.CharacterDialog import DialogBox
from UIComponents.Pause import Pause
from UIComponents.Transition import Transition
from UIComponents.ChoiceMenu import ChoiceMenu

from Objects.ObjectsManager import ObjectsManager
from Objects.KickInteraction import KickInteraction
from Objects.Scene1.Waiter import Waiter
from Objects.Scene1.Secret import Secret
from Objects.samWalk import samWalk

from SoundManager import SoundManager


class Scene1b(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        self.pauseMenu = Pause(self.ui_manager)
        self.choiceMenu = ChoiceMenu(self.ui_manager,["No", "Yes"])
        self.dialogueBox = DialogBox(25,100,1025,150)
        self.sam = samWalk(135,175,0.4,500)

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

        self.secretTexture = [r"Assets\characters\secret\sad.png",
                            r"Assets\characters\secret\secretSad.png",
                            r"Assets\characters\secret\secretSad.png"]
        
        self.secretCurrentTexture = self.secretTexture[0]

        self.transition = Transition(2000,720)
        self.transition.start("fadeIn")

        self.objectsManager = ObjectsManager()

        self.objectsManager.addObject(KickInteraction("Vending Machine 1",r"Assets\Scene1_Object\vendingMachine1.png",600, 225, self.sam))
        self.objectsManager.addObject(KickInteraction("Vending Machine 2",r"Assets\Scene1_Object\vendingMachine2.png",900, 225, self.sam))
        self.objectsManager.addObject(KickInteraction("Vending Machine 3",r"Assets\Scene1_Object\vendingMachine3.png",1300, 225, self.sam))
        self.objectsManager.addObject(Secret(1500, 175,self.sam,self.dialogueBox))
        self.objectsManager.addObject(Waiter(1800, 175,self.sam,self.dialogueBox,self.choiceMenu,self.transition,self.window))

    def on_show_view(self):
        super().on_show_view()
        self.bgCamera.viewport = self.camera.viewport

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        if not self.pauseMenu.visible:
            self.dialogueBox.update(dt)
            self.choiceMenu.update(dt)
            self.sam.update(dt)

            halfSamWidth = self.sam.currentTexture.width * self.sam.scale / 2
            halfSamHeight = self.sam.currentTexture.height * self.sam.scale / 2

            self.sam.x = max(halfSamWidth,min(self.sam.x, self.mapWidth - halfSamWidth))
            self.sam.y = max(halfSamHeight,min(self.sam.y, self.mapHeight - halfSamHeight))

            self.objectsManager.update(dt)
            self.update_camera(dt)

            self.transition.update(dt)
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

        self.objectsManager.draw()
        for obj in self.objectsManager.interactable_objects:
            obj.drawEffects()
        self.sam.draw()
       
        self.window.default_camera.use()
        self.dialogueBox.draw()
        self.choiceMenu.draw()
        self.pauseMenu.draw()
        self.ui_manager.draw()
        self.transition.draw()
        
    def on_key_press(self, key, modifiers):
        if not self.choiceMenu.visible:
            self.pauseMenu.on_key_press(key, modifiers)

        if self.pauseMenu.visible or self.transition.type is not None or self.choiceMenu.visible:
            return
        
        self.dialogueBox.on_key_press(key,modifiers)
        if self.dialogueBox.closed:
            self.sam.on_key_press(key)

            if key == arcade.key.E and not self.sam.isKicking: #interaction
                for obj in self.objectsManager.interactable_objects:
                    if obj.isNearby:
                        if isinstance(obj, KickInteraction):
                            self.sam.kick(obj.center_x)
                        
                        obj.interact()
                        break
    
    def on_key_release(self, key, modifiers):
        self.sam.on_key_release(key)

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene1b(arcade.csscolor.LIGHT_PINK))
    arcade.run()
import arcade
import random
import BaseView

from UIComponents.CharacterDialog import DialogBox
from UIComponents.CharacterDialog import Dialogue
from UIComponents.Pause import Pause
from UIComponents.Transition import Transition
from UIComponents.ChoiceMenu import ChoiceMenu
from UIComponents.MoneyHUD import MoneyHUD

from Objects.ObjectsManager import ObjectsManager
from Objects.Scene1.KickInteraction import KickInteraction
from Objects.Scene1.ShakeInteraction import ShakeInteraction
from Objects.Scene1.Waiter import Waiter
from Objects.Scene1.Secret import Secret
from Objects.Scene1.samWalk import samWalk

from SoundManager import SoundManager
from Objects.Sound import Sound

class Scene1b(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        
        self.pauseMenu = Pause(self.ui_manager)
        self.choiceMenu = ChoiceMenu(self.ui_manager,["No", "Yes"])
        self.dialogueBox = DialogBox(25,100,1025,150)
        self.sam = samWalk(135,175,0.5)
        self.moneyHUD = MoneyHUD(right=1060,top=650,start=BaseView.BaseView.MONEY)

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

        self.transition = Transition(2000,720)
        self.transition.start("fadeIn")
        self.playedIntro = False

        self.objectsManager = ObjectsManager()
        self.objectsManager.addObject(KickInteraction("Vending Machine 1",r"Assets\Scene1_Object\vendingMachine1.png",500, 210, self.sam,self.dialogueBox,self.objectsManager,scale=0.9))
        self.objectsManager.addObject(KickInteraction("Vending Machine 2",r"Assets\Scene1_Object\vendingMachine2.png",900, 210, self.sam,self.dialogueBox,self.objectsManager,scale=0.9))
        self.objectsManager.addObject(ShakeInteraction("Vending Machine 3",r"Assets\Scene1_Object\vendingMachine3.png",1300, 210, self.sam,self.dialogueBox,self.objectsManager,scale=0.9))
        self.objectsManager.addObject(KickInteraction("Trash Can 1",r"Assets\Scene1_Object\trashCan1.png",1900, 150, self.sam,self.dialogueBox,self.objectsManager,scale=0.7,drop="Purse"))
        self.objectsManager.addObject(KickInteraction("Trash Can 2",r"Assets\Scene1_Object\trashCan2.png",1100, 150, self.sam,self.dialogueBox,self.objectsManager,scale=0.7))
        self.objectsManager.addObject(ShakeInteraction("Trash Can 3",r"Assets\Scene1_Object\trashCan3.png",300, 150, self.sam,self.dialogueBox,self.objectsManager,scale=0.7))
        self.objectsManager.addObject(Secret(1500, 175,1,self.sam,self.dialogueBox))
        self.objectsManager.addObject(Waiter(1650, 175,1,self.sam,self.dialogueBox,self.choiceMenu,self.transition,self.window))

    def on_show_view(self):
        super().on_show_view()
        Sound.play_bgm(SoundManager.town)
        self.bgCamera.viewport = self.camera.viewport

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        if self.transition.isFinished() and not self.playedIntro:
            self.playedIntro = True
            self.dialogueBox.addDialog(Dialogue("I need to find some money lying around here as Roger said.",name="Sam", sound=SoundManager.sam))
            self.dialogueBox.addDialog(Dialogue("Since I know Lang Zi Ti Qiu (浪子踢球), I'm very confident in my kicking skills.",name="Sam", sound=SoundManager.sam))
            self.dialogueBox.addDialog(Dialogue("I also heard there's a restaurant called 'Gourmet Bar'.",name="Sam", sound=SoundManager.sam))
            self.dialogueBox.addDialog(Dialogue("I should head there once I found enough money.",name="Sam", sound=SoundManager.sam))

        if not self.pauseMenu.visible:
            self.dialogueBox.update(dt)
            self.choiceMenu.update(dt)
            self.sam.update(dt)

            halfSamWidth = self.sam.currentTexture.width * self.sam.scale / 2
            self.sam.x = max(halfSamWidth,min(self.sam.x, self.mapWidth - halfSamWidth))

            self.objectsManager.update(dt)
            self.update_camera(dt)
            self.transition.update(dt)
            self.moneyHUD.money = BaseView.BaseView.MONEY
            self.moneyHUD.update(dt)
        else:
            self.pauseMenu.update(dt)

    def update_camera(self, dt):
        halfWidth = self.WORLD_W / 2

        #Main camera follows Sam within map boundaries
        targetX = max(halfWidth,min(self.sam.x, self.mapWidth - halfWidth))

        #Smooth movement
        currentX = self.camera.position[0]
        smooth = min(1.0, self.cameraSpeed * dt)

        self.camera.position = (
            currentX + (targetX - currentX) * smooth,
            250
        )

        #Background moves slower
        cameraX = self.camera.position[0]

        self.bgCamera.position = (
            halfWidth + (cameraX - halfWidth) * self.bgSpeed,
            250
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
        self.moneyHUD.draw()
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
                        if isinstance(obj, ShakeInteraction):#needed because shake is subclass but no need kick
                            obj.interact()
                            break
                        elif  isinstance(obj, KickInteraction):
                            self.sam.kick(obj.center_x)#play kick animation 
                        obj.interact() #for kick and person
                        break
    
    def on_key_release(self, key, modifiers):
        self.sam.on_key_release(key)

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene1b(arcade.csscolor.LIGHT_PINK))
    arcade.run()
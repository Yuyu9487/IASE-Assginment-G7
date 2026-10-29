import arcade
import arcade.gui
import BaseView
from UIComponents.CharacterDialog import DialogBox
from UIComponents.CharacterDialog import Dialogue
from UIComponents.Pause import Pause
from SoundManager import SoundManager

class Scene1a(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        # self.menuPath = arcade.load_texture(r"Assets\scenes\Main Menu.png")
        self.pauseMenu = Pause(hover_sound=SoundManager.waiter)

        self.dialogueBox = DialogBox()
        self.dialogueBox.addDialog(Dialogue("In Yuyu City, there lived a boy called Sam."))
        self.dialogueBox.addDialog(Dialogue("Sam was a poor college student struggling to make ends meet."))
        self.dialogueBox.addDialog(Dialogue("I'm starving! Let's see what I have in the fridge!",name="Sam",sound=SoundManager.sam))
        self.dialogueBox.addDialog(Dialogue(". . . . . . . . . . . . .",name="Sam",sound=SoundManager.sam))
        self.dialogueBox.addDialog(Dialogue("I'm so hungry...",name="Sam",sound=SoundManager.sam))
        self.dialogueBox.addDialog(Dialogue("His wallet was nearly empty, his stomach was growling."))
        self.dialogueBox.addDialog(Dialogue("DIE DIE DIE DIE DIE DIE DIE DIE DIE",arcade.color.RED,size=30,speed=5))

        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="Narrator"))
        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="Sam",sound=SoundManager.sam))
        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="loveInterest",sound=SoundManager.loveInterest))
        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="police",sound=SoundManager.police))
        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="waiter",sound=SoundManager.waiter))
        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="Cashier",sound=SoundManager.cashier))
        # self.dialogueBox.addDialog(Dialogue("This is a voice test, how do I sound?...",name="Dog",sound=SoundManager.dog))


    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        if not self.pauseMenu.visible:
            self.dialogueBox.update(dt)
        else:
            self.pauseMenu.update(dt)

    def on_draw(self):
        super().on_draw()

        self.ui_manager.draw()
        self.dialogueBox.draw()
        self.window.default_camera.use()
        self.pauseMenu.draw()

    def on_mouse_motion(self, x, y, dx, dy):
        self.pauseMenu.on_mouse_motion(x,y)

    def on_mouse_press(self, x, y, button, modifiers):
        if self.pauseMenu.visible:
            if button == arcade.MOUSE_BUTTON_LEFT:
                self.pauseMenu.on_mouse_press(x, y, self)

    def on_key_press(self, key, modifiers):
        if not self.pauseMenu.visible:
            self.dialogueBox.on_key_press(key,modifiers)
        self.pauseMenu.on_key_press(key,modifiers)
        return
    
    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1a")
    window.show_view(Scene1a(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
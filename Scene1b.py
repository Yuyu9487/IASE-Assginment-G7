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
        # self.menuPath = arcade.load_texture(r"Assets\scenes\Main Menu.png")
        self.pauseMenu = Pause(hover_sound=SoundManager.waiter)
        self.dialogueBox = DialogBox()
        self.sam = samWalk(540,300,0.5)


    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        if not self.pauseMenu.visible:
            self.dialogueBox.update(dt)
            self.sam.update(dt)
        else:
            self.pauseMenu.update(dt)
    
    def on_draw(self):
        super().on_draw()

        self.ui_manager.draw()
        self.sam.draw()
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
            self.sam.on_key_press(key)
        self.pauseMenu.on_key_press(key,modifiers)
    
    def on_key_release(self, key, modifiers):
        self.sam.on_key_release(key)

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene1b(arcade.csscolor.LIGHT_PINK))
    arcade.run()
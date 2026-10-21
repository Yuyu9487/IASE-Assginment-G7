import arcade
import arcade.gui
import BaseView
#for effect
from SoundManeger import SoundManager

class Scene4(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        # create sound manager
        self.sound=SoundManager()

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        return

    def on_draw(self):
        super().on_draw()

        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):
        # press SPACE to play dog sound
        if key==arcade.key.SPACE:
            self.sound.play_dog()
    
    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene4(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
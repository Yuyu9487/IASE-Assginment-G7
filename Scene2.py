import arcade
import arcade.gui
import BaseView
from Objects.Scene2.Ball import Ball


class Scene2(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        self.Sprite_list = arcade.SpriteList()
        self.Sprite_list.append(Ball(12,23,23,23))

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        return

    def on_draw(self):
        super().on_draw()
        self.Sprite_list.draw()

        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):
        return
    
    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene2(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
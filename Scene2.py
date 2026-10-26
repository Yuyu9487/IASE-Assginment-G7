import arcade
import arcade.gui
import BaseView
import Images.img_transform as img_t
from Objects.Scene2.Item import Ball, Chair, Table, Window, Lamp, Character, Bookshelf, Candle




class Scene2(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        self.Sprite_list = arcade.SpriteList()
        self.Sprite_list.append(Ball(400, 150, 60, 60))
        self.Sprite_list.append(Table(450, 130, 200, 120))
  

        testSprite = arcade.Sprite(
            img_t.createTexture(
                img_t.loadImage("Assets/Scene2_Object/Ball.png")
                , "test"),
                1.0,
                200.0,
                100.0
            )
        testSprite.texture
        self.Sprite_list.append(testSprite)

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
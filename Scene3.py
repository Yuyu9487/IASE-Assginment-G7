import arcade
import arcade.gui
import BaseView
import Objects.ImageObject as ImgObj

class Scene3(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        self.sprite_list = arcade.SpriteList()
        self.sprite_list.append(ImgObj.ImageObject("obj1", r"Assets\Scene3_Object\Test Table.png", 100, 100, 100, 100))

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        for obj in self.sprite_list:
            obj.update()
        return

    def on_draw(self):
        super().on_draw()
        self.sprite_list.draw()

        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):
        return
    
    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene3(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
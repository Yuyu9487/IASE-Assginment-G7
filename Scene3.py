import arcade
import arcade.gui
import BaseView
from Objects.ImageObject import ImageObject
from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.TreePot import TreePot

class Scene3(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        self.objManager = ObjectsManager()
        # outside
        self.objManager.addObject(ImageObject(name="outside", image_path=r"Assets/Scene3_Object/Scene3_outside.png", center_x=self.WORLD_W/2,
                                              center_y=self.WORLD_H/2, w = self.WORLD_W, h = self.WORLD_H, layer = 0))
        self.objManager.addObject(ImageObject(name="wall", image_path=r"Assets/Scene3_Object/Scene3.png", center_x=self.WORLD_W/2,
                                              center_y=self.WORLD_H/2, w = self.WORLD_W, h = self.WORLD_H, layer = 3))

        # inside
        self.objManager.addObject(TreePot(100, 200))
        self.objManager.addObject(TreePot(300, 200))

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        self.objManager.update(dt)

    def on_draw(self):
        super().on_draw()
        self.objManager.draw()

        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):
        return
    
    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene3(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
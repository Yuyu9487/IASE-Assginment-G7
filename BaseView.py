import arcade
import arcade.gui

class BaseView(arcade.View):
    WORLD_H = 500
    WORLD_W = 900

    def __init__(self, backgroundColor):
        super().__init__()
        self.backgroundColor = backgroundColor

        # UI Manager
        self.ui_manager = arcade.gui.UIManager()
        self.ui_manager.enable()

        # Camera 2D
        self.camera : arcade.Camera2D = arcade.Camera2D()
        self.camera.projection = arcade.LRBT(0, self.WORLD_W, 0, self.WORLD_H)
        self.camera.position = (0, 0)

    def on_show_view(self):
        arcade.set_background_color(self.backgroundColor)
        self.camera.viewport = self.window.rect
        self.ui_manager.enable()

    def on_hide_view(self):
        self.ui_manager.disable()

    def on_update(self, dt):
        return

    def on_draw(self):
        # Activate camera before drawing
        self.camera.use()

        self.clear()

    def on_key_press(self, key, modifiers):
        return

    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Base View")
    window.show_view(BaseView(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
import arcade
import arcade.gui

class ParticleFireView(arcade.View):
    def __init__(self, width, height, backgroundColor):
        super().__init__()
        self.backgroundColor = backgroundColor

        self.ui_manager = arcade.gui.UIManager()
        self.ui_manager.enable()

    def on_show_view(self):
        arcade.set_background_color(self.backgroundColor)
        self.ui_manager.enable()

    def on_hide_view(self):
        self.ui_manager.disable()

    def on_update(self, dt):
        return

    def on_draw(self):
        print("YUYU IS GAY")
        self.clear()

        self.ui_manager.draw()
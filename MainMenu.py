import arcade
import arcade.gui
import BaseView

class MainMenu(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        self.start_button = arcade.gui.UIFlatButton(
            text="Start New Game",
            width=300,
            height=70,
        )

        self.setting_button = arcade.gui.UIFlatButton(
            text="Setting",
            width=300,
            height=70,
        )

        self.exit_button = arcade.gui.UIFlatButton(
            text="Exit",
            width=300,
            height=70,
        )

        @self.start_button.event("on_click")
        def on_start_click(event):
            return

        @self.setting_button.event("on_click")
        def on_setting_click(event):
            return

        @self.exit_button.event("on_click")
        def on_exit_click(event):
            self.window.close()

        self.ui_manager.add(self.start_button)
        self.ui_manager.add(self.setting_button)
        self.ui_manager.add(self.exit_button)

    def on_show_view(self):
        super().on_show_view()

        # set buttons position
        self.start_button.center_x, self.start_button.center_y = self.camera.project((self.WORLD_W / 2, 200))

        self.setting_button.center_x, self.setting_button.center_y = self.camera.project((self.WORLD_W / 2, 150))

        self.exit_button.center_x, self.exit_button.center_y = self.camera.project((self.WORLD_W / 2, 100))

    def on_hide_view(self):
        super().on_hide_view()

    def on_draw(self):
        super().on_draw()

        arcade.draw_text(
            "Gourmet Bar",
            self.WORLD_W / 2,
            400,
            arcade.color.WHITE,
            30,
            anchor_x="center",
            bold=True,
        )

        arcade.draw_text(
            "A normal experience of dining!",
            self.WORLD_W / 2,
            360,
            (190, 195, 205),
            17,
            anchor_x="center",
        )

        self.ui_manager.draw()

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Main Menu")
    window.show_view(MainMenu(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
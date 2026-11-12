
import arcade

from MainMenu import MainMenu
from UIComponents.Button import Button
from UIComponents.Settings import Settings
from SoundManager import SoundManager
from Objects.Sound import Sound

COFFEE = arcade.types.Color(104, 71, 53)
CREAM = arcade.types.Color(255, 241, 214)

WINDOW_WIDTH = 1080
WINDOW_HEIGHT = 720

PANEL_WIDTH = 330
PANEL_HEIGHT = 350

arcade.load_font(r"Assets\fonts\LowresPixel-Regular.otf")


class Pause:
    def __init__(self, ui_manager, width=WINDOW_WIDTH,height=WINDOW_HEIGHT, hover_sound=SoundManager.waiter):

        self.ui_manager = ui_manager
        self.windowWidth = width
        self.windowHeight = height
        self.centerX = width / 2
        self.centerY = height / 2
        self.visible = False

        self.resume_button = Button("Resume",self.centerX, self.centerY + 55,240, 55,hover_sound=hover_sound)
        self.settings_button = Button("Settings",self.centerX, self.centerY - 15,240, 55,hover_sound=hover_sound)
        self.exit_button = Button("Exit to Menu",self.centerX, self.centerY - 85,240, 55,hover_sound=hover_sound)

        self.buttons = [
            self.resume_button,
            self.settings_button,
            self.exit_button
        ]

        #Separate Settings class
        self.settings = Settings(self.ui_manager,self.centerX,self.centerY,onBack=self.close_settings)

        @self.resume_button.event("on_click")
        def resume(event):
            self.hide()

        @self.settings_button.event("on_click")
        def settings(event):
            self.open_settings()

        @self.exit_button.event("on_click")
        def exit_game(event):
            self.hide()
            arcade.get_window().show_view(MainMenu())

    def show(self):
        if self.visible:
            return

        self.visible = True

        for button in self.buttons:
            self.ui_manager.add(button)

        Sound.pause_all()

    def hide(self):
        if not self.visible:
            return

        if self.settings.visible:
            self.settings.hide()
        else:
            for button in self.buttons:
                self.ui_manager.remove(button)

        self.visible = False
        Sound.resume_all()

    def open_settings(self):
        if not self.visible or self.settings.visible:
            return

        for button in self.buttons:
            self.ui_manager.remove(button)

        self.settings.show()

    def close_settings(self):
        if not self.visible:
            return

        for button in self.buttons:
            self.ui_manager.add(button)

    def update(self, dt):
        if not self.visible:
            return

        if self.settings.visible:
            self.settings.update(dt)
        else:
            for button in self.buttons:
                button.update(dt)

    def draw(self):
        if not self.visible:
            return

        arcade.draw_rect_filled(
            arcade.XYWH(
                self.centerX, self.centerY,
                self.windowWidth, self.windowHeight
            ),
            (0, 0, 0, 170)
        )

        arcade.draw_rect_filled(
            arcade.XYWH(
                self.centerX, self.centerY,
                PANEL_WIDTH, PANEL_HEIGHT
            ),
            CREAM
        )

        arcade.draw_rect_outline(
            arcade.XYWH(
                self.centerX, self.centerY,
                PANEL_WIDTH, PANEL_HEIGHT
            ),
            COFFEE,
            border_width=5
        )

        if self.settings.visible:
            self.settings.draw()
        else:
            arcade.draw_text(
                "PAUSED",
                self.centerX,
                self.centerY + 120,
                COFFEE,
                font_size=32,
                font_name="Lower Pixel",
                bold=True,
                anchor_x="center",
                anchor_y="center"
            )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            if self.settings.visible:
                self.settings.hide()
                self.close_settings()
            elif self.visible:
                self.hide()
            else:
                self.show()


import arcade
import arcade.gui

from MainMenu import MainMenu
from UIComponents.Button import Button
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
    def __init__(self, ui_manager, width=WINDOW_WIDTH, height=WINDOW_HEIGHT,hover_sound=SoundManager.waiter):
        self.ui_manager = ui_manager

        self.windowWidth = width
        self.windowHeight = height
        self.centerX = width / 2
        self.centerY = height / 2

        self.visible = False

        self.resume_button = Button(
            "Resume", self.centerX, self.centerY + 55,
            240, 55, hover_sound=hover_sound
        )

        self.settings_button = Button(
            "Settings", self.centerX, self.centerY - 15,
            240, 55, hover_sound=hover_sound
        )

        self.exit_button = Button(
            "Exit to Menu", self.centerX, self.centerY - 85,
            240, 55, hover_sound=hover_sound
        )

        # volume setting
        self.settings_visible = False

        self.volume_slider = arcade.gui.UISlider(x=self.centerX - 110, y=self.centerY-45, width=220, height=30, value=100, min_value=0, max_value=100)

        self.buttons = [self.resume_button,self.settings_button,self.exit_button]

        # setting state
        self.settings_visible = False

        # Back button
        self.back_button = Button(
            "Back",
            self.centerX,
            self.centerY - 105,
            240,
            55,
            hover_sound=hover_sound
        )

        # Return to Pause Menu
        @self.back_button.event("on_click")
        def back(event):

            self.close_settings()

        @self.resume_button.event("on_click")
        def resume(event):
            self.hide()

        @self.settings_button.event("on_click")
        def settings(event):
            self.open_settings()

        @self.volume_slider.event("on_change")
        def on_volume_change(event):
            # Update global volume (0.0 - 1.0)
            Sound.set_global_volume(event.new_value / 100)

            print("Global Volume:", Sound.globalVolume)

        @self.exit_button.event("on_click")
        def exit_game(event):
            # clear pause state before changing scene
            self.hide()

            arcade.get_window().show_view(MainMenu())

    def show(self): #only show or hide button when needed
        if self.visible:
            return
        
        self.visible = True
        self.settings_visible = False

        for button in self.buttons:
            self.ui_manager.add(button)

        Sound.pause_all()

    def hide(self):
        if not self.visible:
            return

        if self.settings_visible:
            self.ui_manager.remove(self.volume_slider)
            self.ui_manager.remove(self.back_button)
            self.settings_visible = False

        for button in self.buttons:
            self.ui_manager.remove(button)


        self.visible = False

        Sound.resume_all()


    def draw(self):
        if not self.visible:
            return

        arcade.draw_rect_filled( #screen to go darker
            arcade.XYWH(
                self.centerX, self.centerY,
                self.windowWidth, self.windowHeight
            ),
            (0, 0, 0, 170)
        )

        arcade.draw_rect_filled( #inside
            arcade.XYWH(
                self.centerX, self.centerY,
                PANEL_WIDTH, PANEL_HEIGHT
            ),
            CREAM
        )

        arcade.draw_rect_outline( #outline
            arcade.XYWH(
                self.centerX, self.centerY,
                PANEL_WIDTH, PANEL_HEIGHT
            ),
            COFFEE,
            border_width=5
        )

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

        if self.settings_visible:
            arcade.draw_text(
                "Volume",
                self.centerX,
                self.centerY + 10,
                COFFEE,
                font_size=18,
                anchor_x="center",
                anchor_y="center"
            )

            arcade.draw_text(
                f"{Sound.globalVolume * 100:.0f}%",
                self.centerX,
                self.centerY - 65,
                COFFEE,
                font_size=16,
                anchor_x="center",
                anchor_y="center"
            )

    def update(self, dt):
        if not self.visible:
            return

        if self.settings_visible:
            self.back_button.update(dt)

        else:
            for button in self.buttons:
                button.update(dt)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            if self.visible:
                self.hide()
            else:
                self.show()

    
    def open_settings(self):

        if not self.visible or self.settings_visible:
            return

        self.settings_visible = True

        # Hide Pause Menu buttons
        for button in self.buttons:
            self.ui_manager.remove(button)

        # Show Settings controls
        self.volume_slider.value = Sound.globalVolume * 100
        self.ui_manager.add(self.volume_slider)
        self.ui_manager.add(self.back_button)


    def close_settings(self):

        if not self.settings_visible:
            return

        self.settings_visible = False

        # Hide Settings controls
        self.ui_manager.remove(self.volume_slider)
        self.ui_manager.remove(self.back_button)

        # Restore Pause Menu buttons
        if self.visible:
            for button in self.buttons:
                self.ui_manager.add(button)


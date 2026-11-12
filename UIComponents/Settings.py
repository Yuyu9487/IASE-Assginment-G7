
import arcade
import arcade.gui

from UIComponents.Button import Button
from SoundManager import SoundManager
from Objects.Sound import Sound

COFFEE = arcade.types.Color(104, 71, 53)


class Settings:
    def __init__(self, ui_manager, centerX, centerY, onBack=None):
        self.ui_manager = ui_manager
        self.centerX = centerX
        self.centerY = centerY
        self.onBack = onBack
        self.visible = False

        #Master volume
        self.volume_slider = arcade.gui.UISlider(
            x=centerX - 110,
            y=centerY + 25,
            width=220,
            height=30,
            value=Sound.globalVolume * 100,
            min_value=0,
            max_value=100
        )

        #Background music volume
        self.bgm_slider = arcade.gui.UISlider(
            x=centerX - 110,
            y=centerY - 65,
            width=220,
            height=30,
            value=Sound.bgmVolume * 100,
            min_value=0,
            max_value=100
        )

        self.back_button = Button("Back",centerX,centerY - 125,240, 45,hover_sound=SoundManager.waiter)

        @self.volume_slider.event("on_change")
        def change_volume(event):
            Sound.set_global_volume(event.new_value / 100)

        @self.bgm_slider.event("on_change")
        def change_bgm(event):
            Sound.set_bgm_volume(event.new_value / 100)

        @self.back_button.event("on_click")
        def back(event):
            self.hide()

            if self.onBack:
                self.onBack()

    def show(self):
        if self.visible:
            return

        self.visible = True

        #Restore current volume values
        self.volume_slider.value = Sound.globalVolume * 100
        self.bgm_slider.value = Sound.bgmVolume * 100

        self.ui_manager.add(self.volume_slider)
        self.ui_manager.add(self.bgm_slider)
        self.ui_manager.add(self.back_button)

    def hide(self):
        if not self.visible:
            return

        self.visible = False

        self.ui_manager.remove(self.volume_slider)
        self.ui_manager.remove(self.bgm_slider)
        self.ui_manager.remove(self.back_button)

    def update(self, dt):
        if self.visible:
            self.back_button.update(dt)

    def draw(self):
        if not self.visible:
            return

        arcade.draw_text(
            "SETTINGS",
            self.centerX,
            self.centerY + 125,
            COFFEE,
            font_size=28,
            font_name="Lower Pixel",
            anchor_x="center",
            anchor_y="center"
        )

        arcade.draw_text(
            f"Master Volume: {Sound.globalVolume * 100:.0f}%",
            self.centerX,
            self.centerY + 75,
            COFFEE,
            font_size=15,
            anchor_x="center",
            anchor_y="center"
        )

        arcade.draw_text(
            f"BGM Volume: {Sound.bgmVolume * 100:.0f}%",
            self.centerX,
            self.centerY - 15,
            COFFEE,
            font_size=15,
            anchor_x="center",
            anchor_y="center"
        )

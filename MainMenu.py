
import arcade
import BaseView

from UIComponents.Button import Button
from SoundManager import SoundManager
from Objects.Sound import Sound
from UIComponents.Settings import Settings
from UIComponents.Transition import Transition



class MainMenu(BaseView.BaseView):
    def __init__(self):
        super().__init__(arcade.color.LIGHT_PINK)
        BaseView.BaseView.MONEY = 0
        BaseView.BaseView.ORDER_FEE = 0
        BaseView.BaseView.FOUND = False
        BaseView.BaseView.HELPED = False

        self.transition = Transition(1080,720)
        self.transition.start("fadeIn")

        #Background variants
        self.backgrounds = [
            arcade.load_texture(r"Assets\scenes\MainMenu.png"),
            arcade.load_texture(r"Assets\scenes\MainMenu2.png")
        ]

        self.startGame = False
        self.backgroundIndex = 0
        self.backgroundTimer = 0
        self.backgroundInterval = 1

        #Button positions on the right panel
        centerX = 800
        centerY = 360

        self.startButton = Button("START GAME",centerX, centerY +45,270, 65,hover_sound=SoundManager.waiter)
        self.settingsButton = Button("SETTINGS",centerX, centerY-45,270, 65,hover_sound=SoundManager.waiter)
        self.exitButton = Button("EXIT",centerX, centerY -135,270, 65,hover_sound=SoundManager.waiter)
        self.buttons = [self.startButton,self.settingsButton,self.exitButton]

        #Add buttons to UIManager
        for button in self.buttons:
            self.ui_manager.add(button)

        self.settings = Settings(self.ui_manager,centerX,centerY,onBack=self.close_settings)

        @self.startButton.event("on_click")
        def start_game(event):
            self.startGame = True
            if self.transition.type == "fadeOut":
                return
            self.transition.start("fadeOut")

        @self.settingsButton.event("on_click")
        def settings(event):
            self.open_settings()

        @self.exitButton.event("on_click")
        def exit_game(event):
            if self.transition.type == "fadeOut":
                return
            self.transition.start("fadeOut")

    def on_show_view(self):
        super().on_show_view()
        Sound.play_bgm(SoundManager.title)

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        self.backgroundTimer += dt

        if self.backgroundTimer >= self.backgroundInterval:
            self.backgroundTimer -= self.backgroundInterval
            self.backgroundIndex = (self.backgroundIndex + 1) % 2 #switch between 0 and 1

        if self.settings.visible:
            self.settings.update(dt)
        else:
            for button in self.buttons:
                button.update(dt)

        transitionType = self.transition.type
        self.transition.update(dt)

        if transitionType == "fadeOut" and self.transition.isFinished() and self.startGame:
            from Scene1a import Scene1a  # Avoid circular import
            self.window.show_view(Scene1a(arcade.csscolor.LIGHT_PINK))
            return
        if transitionType == "fadeOut" and self.transition.isFinished():
            arcade.get_window().close()
        
    def on_draw(self):
        super().on_draw()

        #Draw background using world coordinates (900 x 500)
        self.camera.use()

        arcade.draw_texture_rect(
            self.backgrounds[self.backgroundIndex],
            arcade.XYWH(
                self.WORLD_W / 2,
                self.WORLD_H / 2,
                self.WORLD_W,
                self.WORLD_H
            )
        )

        #Buttons use window coordinates (1080 x 720)
        self.window.default_camera.use()
        if self.settings.visible:
            arcade.draw_rect_filled(
                arcade.XYWH(800, 360, 330, 350),
                arcade.types.Color(255, 241, 214)
            )

            arcade.draw_rect_outline(
                arcade.XYWH(800, 360, 330, 350),
                arcade.types.Color(104, 71, 53),
                border_width=5
            )
            self.settings.draw()

        self.ui_manager.draw()
        self.transition.draw()

    def open_settings(self):
        if self.settings.visible:
            return

        #Hide main menu buttons
        for button in self.buttons:
            self.ui_manager.remove(button)

        self.settings.show()


    def close_settings(self):
        #Restore main menu buttons
        for button in self.buttons:
            self.ui_manager.add(button)


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Gourmet Bar")
    window.show_view(MainMenu())
    arcade.run()

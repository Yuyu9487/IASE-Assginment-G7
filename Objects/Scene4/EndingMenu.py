import arcade
import BaseView
from UIComponents.Button import Button
from SoundManager import SoundManager
from Objects.Sound import Sound


class EndingMenu(BaseView.BaseView):

    def __init__(self, current_ending=""):
        super().__init__(arcade.color.BLACK)

        self.currentEnding = current_ending

        self.walletButton = Button(
            "Pick Up Wallet",
            450, 340, 300, 50,
            hover_sound=SoundManager.waiter
        )

        self.helpButton = Button(
            "Help Alex",
            450, 275, 300, 50,
            hover_sound=SoundManager.waiter
        )

        self.noHelpButton = Button(
            "Don't Help Alex",
            450, 210, 300, 50,
            hover_sound=SoundManager.waiter
        )

        self.menuButton = Button(
            "Back to Main Menu",
            450, 125, 300, 50,
            hover_sound=SoundManager.waiter
        )

        self.ui_manager.add(self.walletButton)
        self.ui_manager.add(self.helpButton)
        self.ui_manager.add(self.noHelpButton)
        self.ui_manager.add(self.menuButton)

        @self.walletButton.event("on_click")
        def pick_wallet(event):
            # player has enough money to pay
            BaseView.BaseView.FOUND = True
            BaseView.BaseView.HELPED = False
            BaseView.BaseView.MONEY = 100
            # BaseView.BaseView.ORDER_FEE = 80
            self.restart_scene4()

        @self.helpButton.event("on_click")
        def help_alex(event):
            # not enough money, but Alex helps
            BaseView.BaseView.HELPED = True
            BaseView.BaseView.MONEY = 0
            # BaseView.BaseView.ORDER_FEE = 80
            self.restart_scene4()

        @self.noHelpButton.event("on_click")
        def dont_help_alex(event):
            # not enough money, no help
            BaseView.BaseView.HELPED = False
            BaseView.BaseView.MONEY = 0
            # BaseView.BaseView.ORDER_FEE = 80
            self.restart_scene4()

        @self.menuButton.event("on_click")
        def back_to_menu(event):
            Sound.stop_bgm()

            from MainMenu import MainMenu

            self.window.set_size(1080, 720)
            self.window.show_view(MainMenu())

    def restart_scene4(self):
        Sound.stop_bgm()

        # avoid circular imports when 2 files import each other
        # delay import until restart
        from Scene4 import Scene4

        self.window.set_size(900, 500)
        self.window.show_view(
            Scene4(arcade.color.BLACK)
        )

    def on_show_view(self):
        self.window.set_size(900, 500)
        super().on_show_view()

    def on_draw(self):
        super().on_draw()

        arcade.draw_text(
            "STORY COMPLETE!",
            450, 445,
            arcade.color.GOLD,
            30,
            bold=True,
            anchor_x="center"
        )

        arcade.draw_text(
            f"Current Ending: {self.currentEnding}",
            450, 410,
            arcade.color.WHITE,
            16,
            anchor_x="center"
        )

        arcade.draw_text(
            "Would you like to change your decision?",
            450, 385,
            arcade.color.WHITE,
            14,
            anchor_x="center"
        )

        self.window.default_camera.use()
        self.ui_manager.draw()

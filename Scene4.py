import arcade
import arcade.gui
import BaseView
#for effect
from SoundManager import SoundManager
from pathlib import Path

class Scene4(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        # store message for mouse in\nteraction
        self.message=""

        # asset folder
        asset_folder = Path(r"C:\Users\USER\Documents\GitHub\IASE-Assginment-G7\Assets\scene4_object")

        # load background
        self.background = arcade.load_texture(str(asset_folder / "Full counter scene.PNG"))

        # load scene objects
        self.menu = arcade.load_texture(str(asset_folder / "menu.PNG"))

        self.desktop = arcade.load_texture(str(asset_folder / "desktop.PNG"))

        self.donation = arcade.load_texture(str(asset_folder / "donation.PNG"))

        self.flower = arcade.load_texture(str(asset_folder / "flower.PNG"))

        self.history = arcade.load_texture(str(asset_folder / "history.PNG"))

        self.money_machine = arcade.load_texture(str(asset_folder / "money machine.PNG"))

        self.police_car = arcade.load_texture(str(asset_folder / "police car.PNG"))

        self.coin = arcade.Sprite(str(asset_folder / "coin.PNG"), scale=1.0)

        # set initial position
        self.coin.center_x=450
        self.coin.center_y=250

        # coin initially hidden
        self.showCoin = False

        # coin falling animation
        self.coinFalling=False

        # falling speed
        self.coinSpeed=150

        # police car hidden
        self.showPolice = False

        # avoid dialog duplicate
        self.dialogOpen = False


    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):
        # check whether coin is falling
        if self.coinFalling:
            # move coin downward
            self.coin.center_y -= self.coinSpeed * dt
            # check if coin reach jar
            if self.coin.center_y <= 175:
                # stop falling
                self.coinFalling=False
                # hide coin
                self.showCoin=True

# draw the asset
    def on_draw(self):
        super().on_draw()

        # draw background
        # left, buttom, width, height
        arcade.draw_texture_rect(self.background, arcade.LBWH(0,0,900,500))

        # draw menu
        arcade.draw_texture_rect(self.menu, arcade.LBWH(0,0,900,500))

        # draw desktop
        arcade.draw_texture_rect(self.desktop, arcade.LBWH(0,0,900,500))

        # draw donation
        arcade.draw_texture_rect(self.donation, arcade.LBWH(0,0,900,500))

        # draw flower
        arcade.draw_texture_rect(self.flower, arcade.LBWH(0,0,900,500))

        # draw history
        arcade.draw_texture_rect(self.history, arcade.LBWH(0,0,900,500))

        # draw money maachine
        arcade.draw_texture_rect(self.money_machine, arcade.LBWH(0,0,900,500))

        # draw police car
        # police car hide first
        if self.showPolice:
            arcade.draw_texture_rect(self.police_car, arcade.LBWH(0,0,900,500))

        # 
        arcade.draw_text(self.message, 300, 80, arcade.color.WHITE, 20)

        # draw coin only when click
        if self.showCoin:
            arcade.draw_sprite(self.coin)

        self.ui_manager.draw()

    # mouse click
    def on_mouse_press(self, x, y, button, modifiers):

        # do not interact with background when dialog open
        # avoid dialog open and interact with the things
        if self.dialogOpen:
            return
        
        # only respond to left mouse click
        if button == arcade.MOUSE_BUTTON_LEFT:

            # check whether mouse is inside flower area
            if(710 <= x <= 820 and 150 <= y <= 270):
                SoundManager.flower.play()

            # donation area
            elif(825 <= x <= 895 and 165 <= y <= 245):
                # reset position
                self.coin.center_x=450
                self.coin.center_y=350

                # show coin
                self.showCoin=True
                self.coinFalling = True

                SoundManager.donation.play()

            # desktop area
            elif(545 <= x <= 705 and 155 <= y <= 330):
                SoundManager.desktop.play()

            # menu area
            elif(230 <= x <= 780 and 365 <= y <= 500):
                SoundManager.click.play()
                self.show_menu_dialog()

            # history area
            elif(225 <= x <= 355 and 150 <= y <= 260):
                SoundManager.click.play()
                self.show_history_dialog()

            # money machine area
            elif(440 <= x <= 560 and 145 <= y <= 270):
                SoundManager.pos.play()

    def on_key_press(self, key, modifiers):
        # press SPACE to play dog sound
        if key==arcade.key.SPACE:
            SoundManager.dog.play()
    
    def on_key_release(self, key, modifiers):
        return

    # create dialog for history
    def show_history_dialog(self):

        # check whether any dialog open
        # prevent opening multiple dialogs
        if self.dialogOpen:
            return

        # record dialog opened
        self.dialogOpen = True

        self.history_dialog = arcade.gui.UIMessageBox(
            width=400, height=250, message_text="Welcome to Gourmet Bar!\nDiscover our restaurant history.", buttons=["Close"]
        )

        # handle dialog button click
        @self.history_dialog.event("on_action")
        def on_action(event):
            # reset when click button close
            self.dialogOpen = False

        # add dialog to UI Manager
        self.ui_manager.add(self.history_dialog)

    # create dialog for menu
    def show_menu_dialog(self):
        # check whether any dialog open
        # prevent opening multiple dialogs
        if self.dialogOpen:
            return

        # record dialog opened
        self.dialogOpen = True

        self.menu_dialog = arcade.gui.UIMessageBox(
            width=450, height=300, message_text="Gourmet Bar Menu\n\n Pizza - $10\n Burger - $25\n Gnocchi - $21\n Pasta - $12\n Coffee - $9\n Smoothies - $12\n Lassi - $10\n Kombucha - $18", buttons=["Close"]
        )

        # handle dialog button click
        @self.menu_dialog.event("on_action")
        def on_action(event):
            # reset when click button close
            self.dialogOpen = False

        # add dialog to UI Manager
        self.ui_manager.add(self.menu_dialog)        

if __name__ == "__main__":
    window = arcade.Window(900, 500, "Scene 4")
    window.show_view(Scene4(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
import arcade
import arcade.gui
import BaseView
#for effect
from SoundManager import SoundManager
from pathlib import Path
from UIComponents.CharacterDialog import DialogBox, Dialogue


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

        self.cashier = arcade.Sprite(str(asset_folder / "Cashier.PNG"), scale=0.2)

        self.walletClosed = arcade.load_texture(str(asset_folder / "wallet.PNG"))

        self.walletHalf = arcade.load_texture(str(asset_folder / "half_open.PNG"))

        self.walletFull = arcade.load_texture(str(asset_folder / "fully_open.PNG"))

        # wallet state
        # -1=hidden; 0=closed; 1=half open; 2=fully open
        self.walletStage= -1

        # set initial position
        self.coin.center_x=450
        self.coin.center_y=250

        # set cashier position
        self.cashier.center_x=450
        self.cashier.center_y=300

        # coin initially hidden
        self.showCoin = False

        # coin falling animation
        self.coinFalling=False

        # falling speed
        self.coinSpeed=150

        # police car hidden
        self.showPolice = False

        # prevent duplicate 
        self.dialogOpen=False

        self.dialogueBox = DialogBox()

        self.dialog = [Dialogue("Welcome to Gourmet Bar!", name="Cashier"),
                       Dialogue("Hope you enjoy your food.", name="Cashier"),
                       Dialogue("Please proceed to payment when you are ready.", name="Cashier")]

        # add dialogues to the box
        for dialogue in self.dialog:
            self.dialogueBox.addDialog(dialogue)

        # money sprites
        self.moneySprites = arcade.SpriteList()

        # amount and file name
        moneyFiles = [("RM 5", "rm5.PNG"),
                      ("RM 10", "rm10.PNG"),
                      ("RM 50", "rm50.PNG"),
                      ("RM 100", "rm100.PNG"),
                      ("5 sen", "5sen.PNG"),
                      ("10 sen", "10sen.PNG"),
                      ("20 sen", "20sen.PNG"),
                      ("50 sen", "50sen.PNG")]

        # position of money
        moneyPositions = [(450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250)]


        for(amount, filename), (x,y) in zip(moneyFiles, moneyPositions):
            sprite = arcade.Sprite(str(asset_folder / filename), scale=1.0)

            sprite.center_x=x
            sprite.center_y=y

            # store money value as a custom attribute
            sprite.amount = amount

            self.moneySprites.append(sprite)

            self.moneyHitboxes = {
                "RM 5":   (125, 395, 190, 270),
                "RM 10":  (425, 685, 190, 270),
                "RM 50":  (125, 395, 40, 185),
                "RM 100": (425, 685, 40, 185),

                "5 sen":  (735, 825, 180, 285),
                "10 sen": (835, 925, 180, 285),
                "20 sen": (735, 825, 40, 170),
                "50 sen": (835, 925, 40, 170)
            }

        # drag state
        self.draggedMoney = None

        # # avoid dialog duplicate
        # self.dialogOpen = False

        # # dialog below
        # self.showDialogue = True
        # self.dialogueList = ["Welcome to Gourmet Bar!",
        #                      "Hope you enjoy your food.",
        #                      "Please proceed to payment when you are ready."]
        # self.dialogueIndex = 0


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
                self.coin.center_y=175


        self.dialogueBox.update(dt)

        # show wallet after dialogue closed
        if self.dialogueBox.closed and self.walletStage == -1:
            self.walletStage = 0
            print("Wallet appeared")

# draw the asset
    def on_draw(self):
        super().on_draw()

        # draw background
        # left, buttom, width, height
        arcade.draw_texture_rect(self.background, arcade.LBWH(0,0,900,500))

        # draw menu
        arcade.draw_texture_rect(self.menu, arcade.LBWH(0,0,900,500))

        # draw donation
        arcade.draw_texture_rect(self.donation, arcade.LBWH(0,0,900,500))

        # draw flower
        arcade.draw_texture_rect(self.flower, arcade.LBWH(0,0,900,500))

        # draw history
        arcade.draw_texture_rect(self.history, arcade.LBWH(0,0,900,500))

        # draw cashier
        arcade.draw_sprite(self.cashier)

        # # draw money maachine
        # arcade.draw_texture_rect(self.money_machine, arcade.LBWH(0,0,900,500))

        # draw desktop
        arcade.draw_texture_rect(self.desktop, arcade.LBWH(0,0,900,500))

        # draw police car
        # police car hide first
        if self.showPolice:
            arcade.draw_texture_rect(self.police_car, arcade.LBWH(0,0,900,500))

        # 
        arcade.draw_text(self.message, 300, 80, arcade.color.WHITE, 20)

        # draw coin only when click
        if self.showCoin:
            arcade.draw_sprite(self.coin)

        # # cashier talking
        # if self.showDialogue:
        #     arcade.draw_lbwh_rectangle_filled(50,20,800,110, (247,231,207,245))

        #     # border
        #     arcade.draw_lbwh_rectangle_outline(50,20,800,110,(105,65,43), border_width=3)

        #     # draw current dialogue
        #     arcade.draw_text(self.dialogueList[self.dialogueIndex], 75, 55, (70, 45, 30), 16, font_name="Georgia")

        #     # show continue instruction
        #     arcade.draw_text("Click to continue >>", 650, 35, (105, 65, 43), 12, font_name="Georgia")

        # draw cashier box
        self.dialogueBox.draw()

        # draw wallet
        if self.walletStage >= 0:
            if self.walletStage==0:
                walletTexture = self.walletClosed

            elif self.walletStage==1:
                walletTexture = self.walletHalf

            else:
                walletTexture = self.walletFull

            # draw wallet at bottom
            arcade.draw_texture_rect(walletTexture, arcade.LBWH(0, 0, 900, 500))

        # show money when wallet fully opened
        if self.walletStage == 2:
            self.moneySprites.draw()

        self.ui_manager.draw()

    # mouse click
    def on_mouse_press(self, x, y, button, modifiers):

        # do not interact with background when dialog open
        # avoid dialog open and interact with the things
        if self.dialogOpen:
            return

        # wallet interaction
        if self.walletStage >= 0:
            # only respond to left click
            if button == arcade.MOUSE_BUTTON_LEFT:
                # select money when fully open
                if self.walletStage == 2:
                    # check money
                    for money in reversed(list(self.moneySprites)):
                        left, right, bottom, top = self.moneyHitboxes[money.amount]

                        # Check if mouse clicked this money
                        if left <= x <= right and bottom <= y <= top:

                            self.draggedMoney = money

                            print("Selected:", money.amount)

                            return
                
                # open wallet
                if 240 <= x <= 830 and 100 <= y <= 360:
                    if self.walletStage < 2:
                        self.walletStage += 1
                        print("Wallet stage:", self.walletStage)
            # do not trigger other objects
            return

        # prevent click other functions
        if not self.dialogueBox.closed:
            if 25 <= x <= 875 and 25 <= y <= 175:
                return
            

        # # Handle dialogue click
        # if button == arcade.MOUSE_BUTTON_LEFT:

        #     if self.showDialogue and 50 <= x <= 850 and 20 <= y <= 130:

        #         self.dialogueIndex += 1

        #         if self.dialogueIndex >= len(self.dialogueList):
        #             self.showDialogue = False

        #         return
        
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

            # # money machine area
            # elif(440 <= x <= 560 and 145 <= y <= 270):
            #     SoundManager.pos.play()

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        if self.draggedMoney is not None:

            # Move by mouse displacement
            self.draggedMoney.center_x += dx
            self.draggedMoney.center_y += dy

            print(
                "Dragging:",
                self.draggedMoney.amount,
                self.draggedMoney.center_x,
                self.draggedMoney.center_y
            )

    def on_mouse_release(self, x, y, button, modifiers):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if self.draggedMoney is not None:

            # Check cashier drop area
            if 450 <= x <= 680 and 260 <= y <= 440:

                print("Money given:", self.draggedMoney.amount)

                # Remove money
                self.moneySprites.remove(self.draggedMoney)

            else:
                # Return money to original position
                self.draggedMoney.center_x = 450
                self.draggedMoney.center_y = 250

            # Clear selection
            self.draggedMoney = None 

    def on_key_press(self, key, modifiers):

        # ignore whether menu or history popup
        if self.dialogOpen:
            return
        
        # press SPACE to play dog sound
        if key==arcade.key.SPACE:
            self.dialogueBox.on_key_press(key, modifiers)
    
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
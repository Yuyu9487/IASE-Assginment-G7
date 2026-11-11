import arcade
import arcade.gui
import BaseView
#for effect
from SoundManager import SoundManager
from pathlib import Path
from UIComponents.CharacterDialog import DialogBox, Dialogue
from UIComponents.Pause import Pause

# class: wallet, payment, police, restaurantObjects, scene4
class Scene4(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        self.pauseMenu = Pause(self.ui_manager)

        # store message for mouse in\nteraction
        self.message=""

        # asset folder
        asset_folder = Path(r"C:\Users\USER\Documents\GitHub\IASE-Assginment-G7\Assets\scene4_object")

        self.police_car = arcade.load_texture(str(asset_folder / "police car.PNG"))

        # load background
        self.background = arcade.load_texture(str(asset_folder / "Full counter scene.PNG"))

        # load scene objects
        self.menu = arcade.load_texture(str(asset_folder / "menu.PNG"))

        self.desktop = arcade.load_texture(str(asset_folder / "desktop.PNG"))

        self.donation = arcade.load_texture(str(asset_folder / "donation.PNG"))

        self.flower = arcade.load_texture(str(asset_folder / "flower.PNG"))

        self.history = arcade.load_texture(str(asset_folder / "history.PNG"))

        self.money_machine = arcade.load_texture(str(asset_folder / "money machine.PNG"))



        self.coin = arcade.Sprite(str(asset_folder / "coin.PNG"), scale=1.0)

        self.cashier = arcade.Sprite(str(asset_folder / "Cashier.PNG"), scale=0.2)

        self.walletClosed = arcade.load_texture(str(asset_folder / "wallet.PNG"))

        self.walletHalf = arcade.load_texture(str(asset_folder / "half_open.PNG"))

        self.walletFull = arcade.load_texture(str(asset_folder / "fully_open.PNG"))

        self.jail = arcade.load_texture(str(asset_folder / "jail.PNG"))

        self.policeCatch = arcade.load_texture(str(asset_folder / "police_catch.PNG"))

        # police arrest scene hide
        self.showArrest = False

        # police arrest image position
        self.arrestX = 650
        self.arrestY = 0

        # police arrest image movement
        self.arrestSpeed = 500
        self.arrestRotateSpeed = 720

        # police rotation angle
        self.arrestAngle = 0

        # police animation stage
        # 0=spine in; 1=stay; 2=spin out
        self.arrestStage = 0

        # police final position
        self.arrestTargetX = 262

        # police arrest scene duration
        self.arrestTimer=0
        self.arrestDuration=2.0

        # police jail image
        self.showJail = False

        # wallet state
        # -1=hidden; 0=closed; 1=half open; 2=fully open
        self.walletStage= -1

        # show closed wallet after confirming payment
        self.showClosingWallet = False
        self.closingWalletTimer = 0
        self.closingWalletDuration = 1.0

        # wallet set coin initial position
        self.coin.center_x=450
        self.coin.center_y=250

        # scene4 set cashier position
        self.cashier.center_x=450
        self.cashier.center_y=300

        # scene4 cashier movement when police arrest
        self.cashierSpeed = 250
        self.cashierTargetX = 150

        # cashier ori position
        self.cashierOriginalX = 450
        self.cashierReturnSpeed = 400

        # scene4 window area
        self.windowLeft = 5
        self.windowBottom = 220
        self.windowWidth = 225
        self.windowHeight = 170

        # police car size
        self.policeWidth = self.police_car.width
        self.policeHeight = self.police_car.height

        # police car position inside window
        self.policeX = 0
        self.policeY = 0

        # wallet coin initially hidden
        self.showCoin = False

        # wallet coin falling animation
        self.coinFalling=False

        # wallet falling speed
        self.coinSpeed=150

        # police car hidden
        self.showPolice = False

        # police prevent duplicate 
        self.dialogOpen=False

        self.policeDialogueShown = False

        # wallet payment system
        self.totalPrice = 1500
        self.totalPaid = 0

        # wallet money values in sen
        self.moneyValues = {
            "RM 5": 500,
            "RM 10": 1000,
            "RM 50": 5000,
            "RM 100": 10000,
            "5 sen": 5,
            "10 sen": 10,
            "20 sen": 20,
            "50 sen": 50
        }

        # wallet Payment result
        self.paymentFinished = False
        self.paymentSuccess = False
        self.paymentFailed = False
        self.successDialogueClosed = False
        self.paymentMessage = "Press ENTER to confirm payment"

        # wallet Ending dialogue
        self.endDialogueBox = DialogBox()
        self.endDialogueStarted = False

        # Police animation
        self.showPolice = False
        self.policeSpeed = 120

        # scene4
        self.dialogueBox = DialogBox()

        self.dialog = [Dialogue("Welcome to Gourmet Bar!", name="Cashier"),
                       Dialogue("Hope you enjoy your food.", name="Cashier"),
                       Dialogue("Please proceed to payment when you are ready.", name="Cashier")]

        # add dialogues to the box
        for dialogue in self.dialog:
            self.dialogueBox.addDialog(dialogue)

        # wallet money sprites
        self.moneySprites = arcade.SpriteList()
        
        # wallet amount and file name
        moneyFiles = [("RM 5", "rm5.PNG"),
                      ("RM 10", "rm10.PNG"),
                      ("RM 50", "rm50.PNG"),
                      ("RM 100", "rm100.PNG"),
                      ("5 sen", "5sen.PNG"),
                      ("10 sen", "10sen.PNG"),
                      ("20 sen", "20sen.PNG"),
                      ("50 sen", "50sen.PNG")]

        # wallet position of money
        moneyPositions = [(450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250),
                          (450, 250)]

        # wallet zip money 
        for(amount, filename), (x,y) in zip(moneyFiles, moneyPositions):
            sprite = arcade.Sprite(str(asset_folder / filename), scale=1.0)

            sprite.center_x=x
            sprite.center_y=y

            # store money value as a custom attribute
            sprite.amount = amount

            self.moneySprites.append(sprite)

        self.moneyHitboxes = {
            # Banknotes - left and middle
            "RM 100":   (125, 330, 145, 225),
            "RM 10":  (360, 555, 145, 225),
            "RM 50":  (125, 330, 40, 115),
            "RM 5": (360, 555, 40, 115),

            # Coins - right side
            "50 sen":  (605, 675, 140, 215), 
            "20 sen": (690, 765, 140, 215),
            "10 sen": (615, 675, 55, 115),
            "5 sen": (700, 760, 55, 115)
        }

        # wallet drag state
        self.draggedMoney = None
        self.moneyStartX = 450
        self.moneyStartY = 250

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):

        if self.pauseMenu.visible:
            self.pauseMenu.update(dt)
            return

        # Show closed wallet before payment result
        if self.showClosingWallet:

            self.closingWalletTimer += dt

            # Wait until closed wallet display finishes
            if self.closingWalletTimer >= self.closingWalletDuration:

                self.showClosingWallet = False

                # Payment successful
                if self.totalPaid >= self.totalPrice:

                    self.paymentSuccess = True
                    self.paymentMessage = "Payment Successful!"

                    # Cashier thank you dialogue
                    self.endDialogueBox.addDialog(
                        Dialogue(
                            "Thank you! See you again!",
                            name="Cashier"
                        )
                    )

                    self.endDialogueStarted = True

                # Payment failed
                else:

                    self.paymentFailed = True
                    self.paymentMessage = "Not enough money!"

                    # Start police car animation
                    self.policeX = -80
                    self.policeY = 0
                    self.showPolice = True

                    print("police siren is triggered")
                    SoundManager.police_siren.play()

            # Do not update other game animations
            # while the closed wallet is displayed
            return

        
        # wallet check whether coin is falling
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

        # Move police car after payment failed
        if self.paymentFailed and self.showPolice:

            # Move police car to the right
            self.policeX += self.policeSpeed * dt

            # Police car finished passing the window
            if self.policeX >= 230:

                self.showPolice = False

                # Show police dialogue only once
                if not self.policeDialogueShown:

                    self.endDialogueBox.addDialog(
                        Dialogue(
                            "You don't have enough money!",
                            name="Police"
                        )
                    )

                    self.endDialogueBox.addDialog(
                        Dialogue(
                            "You are under arrest!",
                            name="Police"
                        )
                    )

                    self.policeDialogueShown = True
                    self.endDialogueStarted = True


        # Update ending dialogue
        if self.endDialogueStarted:

            self.endDialogueBox.update(dt)

            if self.paymentSuccess and self.endDialogueBox.closed:
                self.successDialogueClosed = True
                self.endDialogueStarted = False

                print("Payment completed. Objects unlocked.")

            # Go to jail after police dialogue closes
            if self.paymentFailed and self.endDialogueBox.closed:

                self.showArrest=True

                self.arrestX = 650
                self.arrestTimer=0

                # start spin in
                self.arrestStage = 0
                self.arrestTimer = 0

                self.endDialogueStarted=False
                SoundManager.moving.play()
                print("Arrest animation started")

        # arrest scene timer
        if self.showArrest:
            # Stage 0: Spin In
            if self.arrestStage == 0:

                # move cashier to left
                if self.cashier.center_x > self.cashierTargetX:
                    self.cashier.center_x -= self.cashierSpeed * dt

                    # stop at target position
                    if self.cashier.center_x < self.cashierTargetX:
                        self.cashier.center_x = self.cashierTargetX

                # Move from right to center
                self.arrestX -= self.arrestSpeed * dt

                # Rotate while moving
                self.arrestAngle += self.arrestRotateSpeed * dt

                if self.arrestX <= self.arrestTargetX:

                    self.arrestX = self.arrestTargetX
                    self.arrestAngle = 0
                    self.arrestStage = 1
                    self.arrestTimer = 0

            # Stage 1: Stay in center
            elif self.arrestStage == 1:

                self.arrestTimer += dt

                if self.arrestTimer >= self.arrestDuration:

                    self.arrestStage = 2

            # Stage 2: Spin Out
            elif self.arrestStage == 2:

                # Move back to the right
                self.arrestX += self.arrestSpeed * dt

                # Rotate while leaving
                self.arrestAngle -= self.arrestRotateSpeed * dt

                # Cashier moves back to original position
                if self.cashier.center_x < self.cashierOriginalX:

                    self.cashier.center_x += self.cashierReturnSpeed * dt

                    # Stop at original position
                    if self.cashier.center_x > self.cashierOriginalX:
                        self.cashier.center_x = self.cashierOriginalX

                    SoundManager.moving.play()

                # Wait until both movements finish
                if (
                    self.arrestX >= 900
                    and self.cashier.center_x >= self.cashierOriginalX
                ):

                    self.showArrest = False
                    self.showJail = True

                    # Play jail sound once
                    SoundManager.no.play()

                    print("Jail scene started")
                
    def on_draw(self):

        super().on_draw()

        # draw background
        # left, buttom, width, height
        arcade.draw_texture_rect(self.background, arcade.LBWH(0,0,900,500))

        if self.showPolice:

            # # # save previous clipping area
            old_scissor = self.window.ctx.scissor

            # # # Clip drawing to the window rectangle
            self.window.ctx.scissor=(
                self.windowLeft,
                self.windowBottom,
                self.windowWidth,
                self.windowHeight
            )

            try:

                arcade.draw_texture_rect(self.police_car,
                        arcade.LBWH(
                            self.policeX,
                            self.policeY,
                            900,
                            500
                        )
                )

            finally:
               # restore
               self.window.ctx.scissor = old_scissor

        # draw menu
        if self.walletStage in (-1,-2):
            arcade.draw_texture_rect(self.menu, arcade.LBWH(0,0,900,500))

        # draw donation
        arcade.draw_texture_rect(self.donation, arcade.LBWH(0,0,900,500))

        # draw flower
        arcade.draw_texture_rect(self.flower, arcade.LBWH(0,0,900,500))

        # draw cashier
        arcade.draw_sprite(self.cashier)

        # draw history
        arcade.draw_texture_rect(self.history, arcade.LBWH(0,0,900,500))

        # # draw money maachine
        # arcade.draw_texture_rect(self.money_machine, arcade.LBWH(0,0,900,500))

        # draw desktop
        arcade.draw_texture_rect(self.desktop, arcade.LBWH(0,0,900,500))

        arcade.draw_text(self.message, 300, 80, arcade.color.WHITE, 20)

        # draw coin only when click
        if self.showCoin:
            arcade.draw_sprite(self.coin)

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

            remaining = max(0, self.totalPrice - self.totalPaid)

            # show total
            arcade.draw_text(f"Total to pay: RM {self.totalPrice / 100:.2f}", 450, 465, arcade.color.BLACK, 18, bold=True, anchor_x="center")

            arcade.draw_text(f"Paid: RM {self.totalPaid / 100:.2f}", 450, 435, arcade.color.BLACK, 16, anchor_x="center")

            arcade.draw_text(f"Remaining: RM {remaining / 100:.2f}", 450, 405, arcade.color.BLACK, 18, anchor_x="center")

        # draw closed wallet before payment result
        if self.showClosingWallet:
            arcade.draw_texture_rect(self.walletClosed, arcade.LBWH(0,0,900,500))

        # end police dialogue
        if self.endDialogueStarted:
            self.endDialogueBox.draw()

        if self.showArrest:
            arcade.draw_texture_rect(self.policeCatch, arcade.LBWH(self.arrestX, self.arrestY, 376, 500), angle=self.arrestAngle)

        if self.showJail:
            arcade.draw_texture_rect(self.jail, arcade.LBWH(0,0,900,500))

        self.window.default_camera.use()
        self.pauseMenu.draw()

        self.ui_manager.draw()

    # mouse click
    def on_mouse_press(self, x, y, button, modifiers):

        if self.pauseMenu.visible:
            return

        if self.showClosingWallet:
            return

        if self.showArrest or self.showJail:
            return

        if self.paymentFailed:
            return

        if self.paymentSuccess and not self.successDialogueClosed:
            return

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

                            SoundManager.money_click.play()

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
            elif((self.walletStage==-1 or (self.walletStage==-2 and self.successDialogueClosed))and 230 <= x <= 780 and 365 <= y <= 500):
                SoundManager.click.play()
                self.show_menu_dialog()

            # history area
            elif(225 <= x <= 355 and 150 <= y <= 260):
                SoundManager.click.play()
                self.show_history_dialog()

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):

        if self.pauseMenu.visible:
            return
        
        if self.paymentFinished:
            return
        
        # Only drag when left mouse button is held
        if not (buttons & arcade.MOUSE_BUTTON_LEFT):
            return

        # Check whether money is selected
        if self.draggedMoney is not None:

            # Move money with mouse movement
            self.draggedMoney.center_x += dx
            self.draggedMoney.center_y += dy

    def on_mouse_release(self, x, y, button, modifiers):

        if self.pauseMenu.visible:
            return
        
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if self.draggedMoney is not None:

            # Check cashier drop area
            if 350 <= x <= 600 and 270 <= y <= 420:

                print("Money given:", self.draggedMoney.amount)

                # get the money value
                moneyValue = self.moneyValues[self.draggedMoney.amount]

                # calculate total paid
                self.totalPaid += moneyValue
                print("Total Paid: RM", self.totalPaid / 100)

                # return money to wallet
                self.draggedMoney.center_x = self.moneyStartX
                self.draggedMoney.center_y = self.moneyStartY

                print("Money returned. Can be used again!")

            else:
                # Return money to original position
                self.draggedMoney.center_x = self.moneyStartX
                self.draggedMoney.center_y = self.moneyStartY
                print("Money returned to wallet")

            # Clear selection
            self.draggedMoney = None 

    def on_key_press(self, key, modifiers):

        self.pauseMenu.on_key_press(key, modifiers)

        if self.pauseMenu.visible:
            return

        # Ignore input when Menu / History popup is open
        if self.dialogOpen:
            return

        if self.showArrest or self.showJail:
            return

        # SPACE - Continue dialogue
        if key == arcade.key.SPACE:

            if self.endDialogueStarted:
                self.endDialogueBox.on_key_press(key, modifiers)
            else:
                self.dialogueBox.on_key_press(key, modifiers)

            return

        # ENTER - Confirm payment
        if key == arcade.key.ENTER:

            if self.walletStage == 2 and not self.paymentFinished:

                self.paymentFinished = True

                # Hide wallet after payment
                self.walletStage = -2

                # show closed wallet first
                self.showClosingWallet = True
                self.closingWalletTimer = 0
                print("showing closed wallet before payment result")

            return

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
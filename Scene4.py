import arcade
import arcade.gui
import BaseView
from pathlib import Path
from SoundManager import SoundManager
from UIComponents.CharacterDialog import DialogBox, Dialogue
from UIComponents.Pause import Pause
from Objects.Scene4.Wallet import Wallet
from Objects.Scene4.Payment import Payment
from Objects.Scene4.Police import Police
from Objects.Scene4.RestaurantObjects import RestaurantObjects
from Objects.Scene4.BungalowView import BungalowView
from Objects.Sound import Sound
from UIComponents.Button import Button
from UIComponents.MoneyHUD import MoneyHUD

class Scene4(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        # testing good or bad ending
        BaseView.BaseView.HELPED

        self.pauseMenu = Pause(self.ui_manager, width=900, height=500)
        self.message = ''

        asset_folder = Path(r'Assets\scene4_object')
        self.background = arcade.load_texture(str(asset_folder / 'Full counter scene.PNG'))
        self.cashier = arcade.Sprite(str(asset_folder / 'Cashier.PNG'), scale=0.2)
        self.cashier.center_x, self.cashier.center_y = 450, 300

        # get player's remaining money
        player_money = BaseView.BaseView.MONEY

        # get total order fee
        order_fee = BaseView.BaseView.ORDER_FEE

        # create MoneyHUD using shared player balance
        self.moneyHUD = MoneyHUD(right=890, top=490, start=player_money)

        self.wallet = Wallet(asset_folder, money_rm=player_money)
        self.payment = Payment(total_price=int(round(order_fee * 100)))

        print(f"player money: RM{player_money:.2f}")
        print(f"order fee: RM{order_fee:.2f}")
        self.changeTexture = arcade.load_texture(str(asset_folder / "Changes.PNG"))

        # Change money states
        self.changeAvailable = False
        self.showChangeMoney = False

        # Blackout effect states
        self.blackoutActive = False
        self.blackoutTimer = 0.0
        self.blackoutDuration = 1.2

        # Load bom and explosion images
        self.bombTexture = arcade.load_texture(str(asset_folder / "bom.PNG"))

        self.explosionTexture = arcade.load_texture(str(asset_folder / "explosion.PNG"))

        # explosion effect
        self.effectStage = None
        self.effectTimer = 0.0

        # animation durations
        self.bombDuration = 0.1
        self.explosionDuration = 0.6

        # effect position of changes
        self.effectX = 450
        self.effectY = 230

        self.police = Police(asset_folder)

        # happy ending
        self.happyEndingStarted = False
        
        self.happyTexture = arcade.load_texture(r"Assets\characters\secret\happy.png")

        self.dialogOpen = False
        self.successDialogueClosed = False
        self.paymentMessage = 'Press ENTER to confirm payment'
        self.dialogueBox = DialogBox()
        for dialog in [
            Dialogue('Welcome to Gourmet Bar!', name='Cashier', sound=SoundManager.cashier),
            Dialogue('Hope you enjoy your food.', name='Cashier', sound=SoundManager.cashier),
            Dialogue('Please proceed to payment when you are ready.', name='Cashier', sound=SoundManager.cashier),
            Dialogue('Kindly press ENTER after dragging your money!.', name='Cashier', sound=SoundManager.cashier)
        ]:
            self.dialogueBox.addDialog(dialog)
        self.endDialogueBox = DialogBox()
        self.endDialogueStarted = False
        self.restaurant = RestaurantObjects(asset_folder, self.show_menu_dialog,
                                            self.show_history_dialog)

        # Ending decision menu button
        self.changeEndingButton = Button(
            "Change Your Decision",
            450, 145,
            300, 50,
            hover_sound=SoundManager.waiter
        )

        self.changeEndingButtonVisible = False

        @self.changeEndingButton.event("on_click")
        def change_ending(event):

            from Objects.Scene4.EndingMenu import EndingMenu

            if self.police.showJail:
                ending = "Bad Ending"
            elif self.payment.paymentSuccess:
                ending = "Normal Ending"
            else:
                ending = "Scene 4"

            self.window.show_view(
                EndingMenu(ending)
            )

        
        # Back to main menu button
        self.endingButton = Button(
            "Back to Main Menu",
            450, 70,
            260, 55,
            hover_sound=SoundManager.waiter
        )

        self.endingButtonVisible = False

        @self.endingButton.event("on_click")
        def back_to_menu(event):
            Sound.stop_bgm()

            from MainMenu import MainMenu

            self.window.set_size(1080, 720)
            self.window.show_view(MainMenu())

    def on_show_view(self):
        self.window.set_size(900, 500)
        super().on_show_view()
        Sound.play_bgm(SoundManager.home)

    def on_hide_view(self):
        super().on_hide_view()

    def on_update(self, dt):

        self.moneyHUD.update(dt)

        if self.pauseMenu.visible:
            self.pauseMenu.update(dt)
            return

        # bomb scaling animation
        if self.effectStage == "bom":

            self.effectTimer += dt

            if self.effectTimer >= self.bombDuration:

                # Switch from bomb to explosion
                self.effectStage = "explosion"
                self.effectTimer = 0.0

                # Play explosion sound
                SoundManager.bomb.play()

            return

        # explosion scaling and fade-out
        if self.effectStage == "explosion":

            self.effectTimer += dt

            if self.effectTimer >= self.explosionDuration:

                # Stop explosion animation
                self.effectStage = None
                self.effectTimer = 0.0

                # Start blackout
                self.blackoutActive = True
                self.blackoutTimer = 0.0

            return

        # update blackout effect
        if self.blackoutActive:

            self.blackoutTimer += dt

            if self.blackoutTimer >= self.blackoutDuration:

                self.blackoutActive = False
                self.blackoutTimer = 0.0

                # show on edialogue after explosion
                self.endDialogueBox = DialogBox()

                self.endDialogueBox.addDialog(Dialogue("Thank you! See you again!", name="Cashier", sound=SoundManager.cashier))

                # start final dialogue
                self.endDialogueStarted = True

            return

        # stop other animation when close wallet
        if self.wallet.showClosingWallet:
            if self.wallet.update(dt):
                if self.payment.confirm():
                    self.paymentMessage = 'Payment Successful!'

                    # player got change
                    self.changeAvailable = self.payment.change > 0

                    # player paid more
                    if self.changeAvailable:
                        self.endDialogueBox.addDialog(
                            Dialogue(f"Here is your change of RM{self.payment.change / 100:.2f}.",
                            name="Cashier",
                            sound=SoundManager.cashier
                            )
                        )

                    else:

                        self.endDialogueBox.addDialog(
                            Dialogue('Thank you! See you again!', name='Cashier', sound=SoundManager.cashier))
  
                    self.endDialogueStarted = True
                else:
                    self.paymentMessage = 'Not enough money!'
                    self.police.start_car()  # siren plays here, once
            return

        self.restaurant.update(dt)
        self.dialogueBox.update(dt)
        if self.dialogueBox.closed and self.wallet.stage == -1:
            self.wallet.stage = 0
            print('Wallet appeared')


        event = self.police.update(dt, self.cashier)

        # dialog when police arrive
        if event == 'dialogue' and self.payment.paymentFailed:

            if BaseView.BaseView.HELPED:

                # happy ending
                self.happyEndingStarted = True

                self.endDialogueBox.addDialog(
                    Dialogue(
                        "Don't worry! I will help you handsome guy!",
                        name="Alex"
                    )
                )

                self.endDialogueBox.addDialog(
                    Dialogue(
                        "You are free to go!",
                        name="Police",
                        sound=SoundManager.police
                    )
                )

            else:

                # normal ending
                self.endDialogueBox.addDialog(
                    Dialogue(
                        "You don't have enough money!",
                        name="Police",
                        sound=SoundManager.police
                    )
                )

                self.endDialogueBox.addDialog(
                    Dialogue(
                        "You are under arrest!",
                        name="Police",
                        sound=SoundManager.police
                    )
                )

            # start dialogue for both endings
            self.endDialogueStarted = True


        if self.endDialogueStarted:
            self.endDialogueBox.update(dt)

            # payment successful
            if self.payment.paymentSuccess and self.endDialogueBox.closed:

                self.successDialogueClosed = True
                self.endDialogueStarted = False

                 # Only show change money if player overpaid
                if self.changeAvailable:
                    self.showChangeMoney = True
                elif not self.endingButtonVisible:
                    self.show_ending_button()

                    print("Payment completed. Objects unlocked.")

            # payment failed
            elif self.payment.paymentFailed and self.endDialogueBox.closed:

                self.endDialogueStarted = False

                if self.happyEndingStarted:
                    Sound.stop_bgm()
                    # Happy ending: switch to BungalowView
                    self.window.show_view(BungalowView())
                    return

                else:

                    # Original ending: arrest
                    self.police.start_arrest()
                    print("Arrest animation started")

        if event == 'jail':
            print("Jail scene started")

            self.show_ending_button()

    def on_draw(self):
        super().on_draw()
        
        arcade.draw_texture_rect(self.background, arcade.LBWH(0,0,900,500))
        self.police.draw_car(self.window)
        self.restaurant.draw(self.wallet.stage, self.cashier)


        arcade.draw_text(self.message, 300, 80, arcade.color.WHITE, 20)
        self.dialogueBox.draw()
        self.wallet.draw(self.payment)
        self.police.draw_front()
        # draw happy ending image
        if self.happyEndingStarted:
            arcade.draw_texture_rect(self.happyTexture, arcade.LBWH(180,30,290,370))
        if self.endDialogueStarted:
            self.endDialogueBox.draw()

        if self.showChangeMoney:
            arcade.draw_texture_rect(self.changeTexture, arcade.LBWH(0,0,900,500))

        
        # draw growing bomb
        if self.effectStage == "bom":

            progress = min(
                1.0,
                self.effectTimer / self.bombDuration
            )

            # bomb grows
            size = 80 + (100 * progress)

            arcade.draw_texture_rect(
                self.bombTexture,
                arcade.XYWH(
                    self.effectX,
                    self.effectY,
                    size,
                    size
                )
            )


        # draw expanding and fading explosion
        elif self.effectStage == "explosion":

            progress = min(
                1.0,
                self.effectTimer / self.explosionDuration
            )

            # explosion grows
            size = 150 + (400 * progress)

            # alpha decreases from 255 to 0
            alpha = max(
                0,
                min(255, int(255 * (1 - progress)))
            )

            arcade.draw_texture_rect(
                self.explosionTexture,
                arcade.XYWH(
                    self.effectX,
                    self.effectY,
                    size,
                    size
                ),
                alpha=alpha
            )

        self.moneyHUD.draw()
        self.window.default_camera.use()
        self.pauseMenu.draw()
        self.ui_manager.draw()

        # draw blackout above everything
        if self.blackoutActive:
            arcade.draw_rect_filled(
                arcade.XYWH(
                    self.window.width / 2,
                    self.window.height / 2,
                    self.window.width,
                    self.window.height
                ),
                arcade.color.BLACK
            )

    def on_mouse_press(self, x, y, button, modifiers):
        if self.pauseMenu.visible or self.wallet.showClosingWallet:
            return
        if self.police.showArrest or self.police.showJail:
            return
        if self.payment.paymentFailed:
            return
        if self.payment.paymentSuccess and not self.successDialogueClosed:
            return
        if self.dialogOpen:
            return

        # prevent interaction during blackout
        if self.blackoutActive or self.effectStage is not None:
            return

        # detect click on change money
        if self.showChangeMoney and button == arcade.MOUSE_BUTTON_LEFT:

            if 365 <= x <= 517 and 186 <= y <= 273:
                # return change to player
                BaseView.BaseView.MONEY += self.payment.change/100

                # update
                self.moneyHUD.money=BaseView.BaseView.MONEY

                self.showChangeMoney = False
                self.changeAvailable = False

                self.effectStage = "bom"
                self.effectTimer = 0.0
                return
            
            return
    
        if self.wallet.stage >= 0:
            if button == arcade.MOUSE_BUTTON_LEFT:
                self.wallet.click(x, y)
            return
        if not self.dialogueBox.closed and 25 <= x <= 875 and 25 <= y <= 175:
            return
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.restaurant.click(x, y, self.wallet.stage, self.successDialogueClosed)

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        if self.pauseMenu.visible or self.payment.paymentFinished:
            return
        if not (buttons & arcade.MOUSE_BUTTON_LEFT):
            return
        self.wallet.drag(x, y, dx, dy)

    def on_mouse_release(self, x, y, button, modifiers):
        if self.blackoutActive:
            return
        
        if self.pauseMenu.visible or button != arcade.MOUSE_BUTTON_LEFT:
            return
        amount = self.wallet.release(x, y)

        if amount is not None:
            # Convert to sen
            amount_sen = Payment.VALUES[amount]

            # add money to Payment
            self.payment.add_money(amount)

            # deduct from shared balance 
            # sen to rm
            BaseView.BaseView.MONEY -= amount_sen / 100

            # Update MoneyHUD
            self.moneyHUD.money = BaseView.BaseView.MONEY

            print("Money dragged:", amount)
            print("Deducted: RM", amount_sen / 100)
            print("Remaining balance: RM", BaseView.BaseView.MONEY)
            print("Total paid: RM", self.payment.totalPaid / 100)


    def on_key_press(self, key, modifiers):
        if self.blackoutActive or self.effectStage is not None:
            return
        
        self.pauseMenu.on_key_press(key, modifiers)
        if self.pauseMenu.visible or self.dialogOpen:
            return
        if self.police.showArrest or self.police.showJail:
            return
        if key == arcade.key.SPACE:
            if self.endDialogueStarted:
                self.endDialogueBox.on_key_press(key, modifiers)
            else:
                self.dialogueBox.on_key_press(key, modifiers)
            return
        if key == arcade.key.ENTER:
            if self.wallet.stage == 2 and not self.payment.paymentFinished:
                # During the one-second animation Payment is not yet confirmed.
                # Prevent a second confirmation by changing wallet stage.
                if self.wallet.start_closing():
                    print('showing closed wallet before payment result')
            return

    def on_key_release(self, key, modifiers):
        return

    def show_history_dialog(self):
        if self.dialogOpen:
            return
        self.dialogOpen = True
        self.history_dialog = arcade.gui.UIMessageBox(
            width=400, height=250,
            message_text='Welcome to Gourmet Bar!\nDiscover our restaurant history.\n\nGourmet Bar was opened since Year 2006\nThere are 4 founders who are Yap, Kaw, Lee, and Guan!',
            buttons=['Close'])
        @self.history_dialog.event('on_action')
        def on_action(event):
            self.dialogOpen = False
        self.ui_manager.add(self.history_dialog)

    def show_menu_dialog(self):
        if self.dialogOpen:
            return
        self.dialogOpen = True
        self.menu_dialog = arcade.gui.UIMessageBox(
            width=450, height=300,
            message_text='Gourmet Bar Menu\n\n Pizza - $10\n Burger - $25\n Gnocchi - $21\n Pasta - $12\n Coffee - $9\n Smoothies - $12\n Lassi - $10\n Kombucha - $18',
            buttons=['Close'])
        @self.menu_dialog.event('on_action')
        def on_action(event):
            self.dialogOpen = False
        self.ui_manager.add(self.menu_dialog)

    def show_ending_button(self):
        if self.endingButtonVisible:
            return

        self.endingButtonVisible = True
        self.ui_manager.add(self.endingButton)

        # Show option to explore other endings
        if not self.changeEndingButtonVisible:
            self.changeEndingButtonVisible = True
            self.ui_manager.add(self.changeEndingButton)



if __name__ == '__main__':
    window = arcade.Window(900, 500, 'Scene 4')
    window.show_view(Scene4(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()

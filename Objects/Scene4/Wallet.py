"""Wallet images, 8 money overlays, and close-wallet transition."""
import arcade
from Objects.Scene4.moneyObjects import MoneyObject
from SoundManager import SoundManager


class Wallet:
    BOUNDS = {
        "RM 100": (125, 330, 145, 225),
        "RM 10": (360, 555, 145, 225),
        "RM 50": (125, 330, 40, 115),
        "RM 5": (360, 555, 40, 115),
        "50 sen": (605, 675, 140, 215),
        "20 sen": (690, 765, 140, 215),
        "10 sen": (615, 675, 55, 115),
        "5 sen": (700, 760, 55, 115),
    }
    MONEY_FILES = [
        ("RM 5", "rm5.PNG"), ("RM 10", "rm10.PNG"),
        ("RM 50", "rm50.PNG"), ("RM 100", "rm100.PNG"),
        ("5 sen", "5sen.PNG"), ("10 sen", "10sen.PNG"),
        ("20 sen", "20sen.PNG"), ("50 sen", "50sen.PNG"),
    ]

    def __init__(self, asset_folder, money_rm=100):
        self.closed = arcade.load_texture(str(asset_folder / 'wallet.PNG'))
        self.half = arcade.load_texture(str(asset_folder / 'half_open.PNG'))
        self.full = arcade.load_texture(str(asset_folder / 'fully_open.PNG'))
        self.stage = -1  # -1 not yet shown; 0 closed; 1 half; 2 open; -2 done
        self.showClosingWallet = False
        self.closingWalletTimer = 0.0
        self.closingWalletDuration = 1.0

        # Get available money from previous scene
        remaining = max(0, int(round(money_rm * 100)))

        # Original denominations (in sen)
        money_values = {
            "RM 100": 10000,
            "RM 50": 5000,
            "RM 10": 1000,
            "RM 5": 500,
            "50 sen": 50,
            "20 sen": 20,
            "10 sen": 10,
            "5 sen": 5
        }

        self.moneySprites = arcade.SpriteList()

        self.draggedMoney = None

        # Store quantity of each denomination
        self.moneyCounts = {}

        # Start from largest denomination
        for amount, filename in sorted(
            self.MONEY_FILES,
            key=lambda item: money_values[item[0]],
            reverse=True
        ):

            value = money_values[amount]

            # Calculate how many notes / coins are needed
            count = remaining // value

            # Calculate remaining money
            remaining = remaining % value

            self.moneyCounts[amount] = count

            # Create the required number of money objects
            for i in range(count):
                money = MoneyObject(
                    amount,
                    asset_folder / filename,
                    self.BOUNDS[amount]
                )

                self.moneySprites.append(money)

            print(f"{amount}: {count}")



        # Debug actual hitbox positions
        for money in self.moneySprites:

            left, right, bottom, top = self.BOUNDS[money.amount]

            test_x = (left + right) / 2
            test_y = (bottom + top) / 2

            print("Money:", money.amount)
            print("Sprite position:", money.center_x, money.center_y)
            print("Sprite scale:", money.scale)
            print("Local hitbox:", money.hit_box.points)
            print("World hitbox:", money.hit_box.get_adjusted_points())
            print(
                "Center collision:",
                money.check_collide_with_point(test_x, test_y)
            )
            print("-------------------------")


    def click(self, x, y):
        print("Wallet clicked:", x, y)
        print("Wallet stage:", self.stage)

        if self.stage == 2:

            for money in reversed(list(self.moneySprites)):

                # Actual hitbox position in world coordinates
                actual_points = money.hit_box.get_adjusted_points()

                # Call teammate's hitbox detection method
                collided = money.check_collide_with_point(x, y)

                print("Money:", money.amount)
                print("Sprite center:", money.center_x, money.center_y)
                print("Hitbox points:", actual_points)
                print("Collision:", collided)

                if collided:

                    self.draggedMoney = money
                    print("Selected money:", money.amount)

                    SoundManager.money_click.play()
                    return True
                
            # if money.amount == "RM 100":
            #     print("Hitbox position:", money.hit_box.position)
            #     print("Hitbox points:", money.hit_box.get_adjusted_points())
            #     print("Collision:", money.check_collide_with_point(x, y))

        if self.stage in (0, 1):
            if 240 <= x <= 830 and 100 <= y <= 360:
                self.stage += 1
                return True

        return False

    def drag(self, x, y, dx, dy):
        print("Wallet.drag called")

        if self.draggedMoney is not None:

            print("Dragging money:", self.draggedMoney.amount)
            print("Mouse movement:", dx, dy)
            print("Can drag:", self.draggedMoney.canDrag)

            self.draggedMoney.on_drag(x, y, dx, dy)

            print(
                "Money position:",
                self.draggedMoney.center_x,
                self.draggedMoney.center_y
            )

        else:
            print("No money selected!")

    def release(self, x, y):
        if self.draggedMoney is None:
            return None

        money = self.draggedMoney

        # Check payment area
        if 350 <= x <= 600 and 270 <= y <= 420:

            amount = money.amount

            # Remove used money from wallet
            self.moneySprites.remove(money)

            self.draggedMoney = None

            return amount

        # Return money if dropped outside payment area
        money.reset_position()
        self.draggedMoney = None

        return None

    def start_closing(self):
        if self.stage != 2 or self.showClosingWallet:
            return False
        self.stage = -2
        self.showClosingWallet = True
        self.closingWalletTimer = 0
        return True

    def update(self, dt):
        if self.showClosingWallet:
            self.closingWalletTimer += dt
            if self.closingWalletTimer >= self.closingWalletDuration:
                self.showClosingWallet = False
                return True  # time to start payment results
        return False

    def draw(self, payment):
        if self.stage >= 0:
            texture = self.closed if self.stage == 0 else self.half if self.stage == 1 else self.full
            arcade.draw_texture_rect(texture, arcade.LBWH(0, 0, 900, 500))
        if self.stage == 2:
            self.moneySprites.draw()
            arcade.draw_text(f'Total to pay: RM {payment.totalPrice/100:.2f}',
                             450, 465, arcade.color.BLACK, 18, bold=True, anchor_x='center')
            arcade.draw_text(f'Paid: RM {payment.totalPaid/100:.2f}',
                             450, 435, arcade.color.BLACK, 16, anchor_x='center')
            arcade.draw_text(f'Remaining: RM {payment.remaining/100:.2f}',
                             450, 405, arcade.color.BLACK, 18, anchor_x='center')
        if self.showClosingWallet:
            arcade.draw_texture_rect(self.closed, arcade.LBWH(0, 0, 900, 500))

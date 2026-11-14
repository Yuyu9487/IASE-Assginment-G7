"""Restaurant decorative assets, donation animation, and interactive click areas."""
import arcade
from Objects.Scene4.restaurantItem import RestaurantItem
from SoundManager import SoundManager
import random
from Particles.Particle import ShineParticle


class RestaurantObjects:
    def __init__(self, asset_folder, show_menu, show_history):
        self.menu = arcade.load_texture(str(asset_folder / 'menu.PNG'))
        self.desktop = arcade.load_texture(str(asset_folder / 'desktop.PNG'))
        self.donation = arcade.load_texture(str(asset_folder / 'donation.PNG'))
        self.flower = arcade.load_texture(str(asset_folder / 'flower.PNG'))
        self.history = arcade.load_texture(str(asset_folder / 'history.PNG'))
        self.brokenVase = arcade.load_texture(str(asset_folder / "Broken vase.PNG"))
        self.coin = arcade.Sprite(str(asset_folder / 'coin.PNG'), scale=1.0)
        self.coin.center_x, self.coin.center_y = 450, 250
        self.showCoin = False
        self.coinFalling = False
        self.coinSpeed = 150
        self.coinParticles=[]

        # track whether vase is broken
        self.isVaseBroken = False

        # Coordinates exactly match the original Scene4, preserving elif priority.
        self.items = [
            RestaurantItem('Flower', asset_folder/'flower.PNG', (710,820,150,270), self.flower_click),
            RestaurantItem('Donation', asset_folder/'donation.PNG', (825,895,165,245), self.donation_click),
            RestaurantItem('Desktop', asset_folder/'desktop.PNG', (545,705,155,330), self.desktop_click),
            RestaurantItem('Menu', asset_folder/'menu.PNG', (230,780,365,500), self.menu_click),
            RestaurantItem('History', asset_folder/'history.PNG', (225,355,150,260), self.history_click),
        ]
        self._show_menu = show_menu
        self._show_history = show_history

    def flower_click(self):
        # avoid multiple trigger
        if self.isVaseBroken:
            return
        
        SoundManager.flower.play()

        self.isVaseBroken = True

    def donation_click(self):
        self.coin.center_x, self.coin.center_y = 450, 350
        self.showCoin = True
        self.coinFalling = True

        # clear previous sparkle particles
        self.coinParticles=[]

        SoundManager.donation.play()

    def desktop_click(self):
        SoundManager.desktop.play()

    def menu_click(self):
        SoundManager.click.play()
        self._show_menu()

    def history_click(self):
        SoundManager.click.play()
        self._show_history()

    def click(self, x, y, wallet_stage, success_dialogue_closed):
        for item in self.items:

            # Keep original menu restrictions
            if item.name == "Menu" and not (
                wallet_stage == -1 or
                (wallet_stage == -2 and success_dialogue_closed)
            ):
                continue

            # Use teammate's inherited hitbox detection
            if item.check_collide_with_point(x, y):

                item.interact()

                return True

        return False

    def update(self, dt):
        # Coin falling animation
        if self.coinFalling:

            self.coin.center_y -= self.coinSpeed * dt

            # Coin reaches donation area
            if self.coin.center_y <= 175:

                self.coinFalling = False
                self.coin.center_y = 175
                self.showCoin = True

                # Generate particles only once
                for i in range(20):

                    particle = ShineParticle(
                        x=855 + random.uniform(-15, 15),
                        y=215 + random.uniform(-10, 10),
                        speedX=0,
                        speedY=0,
                        lifetime=random.uniform(0.5, 1.0),
                        scale=random.uniform(5, 12)
                    )

                    self.coinParticles.append(particle)

        # Update existing particles every frame
        for particle in self.coinParticles:
            particle.update(dt)

        # Remove expired particles
        self.coinParticles = [
            particle for particle in self.coinParticles
            if not particle.is_dead
        ]

    def draw(self, wallet_stage, cashier):
        if wallet_stage in (-1, -2):
            arcade.draw_texture_rect(self.menu, arcade.LBWH(0,0,900,500))
        arcade.draw_texture_rect(self.donation, arcade.LBWH(0,0,900,500))
        if self.isVaseBroken:
            arcade.draw_texture_rect(self.brokenVase, arcade.LBWH(0,0,900,500))
        else:
            arcade.draw_texture_rect(self.flower, arcade.LBWH(0,0,900,500))
            
        arcade.draw_sprite(cashier)  # original layer order intentional
        arcade.draw_texture_rect(self.history, arcade.LBWH(0,0,900,500))
        arcade.draw_texture_rect(self.desktop, arcade.LBWH(0,0,900,500))
        if self.showCoin:
            arcade.draw_sprite(self.coin)

        # Draw coin sparkle effect
        for particle in self.coinParticles:
            particle.draw()

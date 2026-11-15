import arcade
import BaseView
import random
from pathlib import Path
from UIComponents.CharacterDialog import DialogBox, Dialogue
from SoundManager import SoundManager
from Particles.Particle import ShineParticle
from Objects.Sound import Sound
from UIComponents.Button import Button

class BungalowView(BaseView.BaseView):

    def __init__(self, backgroundColor=arcade.color.BLACK):

        super().__init__(backgroundColor)

        # star particle system
        self.starParticles =[]

        # number of stars per second
        self.starEmissionRate = 20

        # time for spawning particles
        self.starSpawnTimer = 0.0

        # kitten sound
        self.endingSoundPlayed = False

        # back to Main Menu button
        self.backButton = Button(
            "Back to Main Menu",
            450, 70,
            260, 55,
            hover_sound=SoundManager.waiter
        )

        self.backButtonVisible = False

        @self.backButton.event("on_click")
        def back_to_menu(event):

            Sound.stop_bgm()

            from MainMenu import MainMenu

            # restore Main Menu window size
            self.window.set_size(1080, 720)

            self.window.show_view(MainMenu())


        # change ending button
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

            self.window.show_view(
                EndingMenu("Good Ending")
            )

        asset_folder = Path("Assets/scene4_object")

        self.background = arcade.load_texture(
            str(asset_folder / "bungalow.PNG")
        )

        # create dialogue
        self.dialogueBox = DialogBox()

        self.dialogueBox.addDialog(
            Dialogue(
                "Welcome to my home! Please, make yourself comfortable.",
                name="Alex"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "You helped me when I needed it most. I haven't forgotten your kindness.",
                name="Alex"
            )
        )

        # add ending dialogues
        self.dialogueBox.addDialog(
            Dialogue(
                "Sometimes, even a small act of kindness can change someone's life.",
                name="Alex"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "Look at those beautiful stars. Don't they make you feel peaceful?",
                name="Alex"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "I love watching the stars twinkle in the night sky.",
                name="Sam",
                sound=SoundManager.sam
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "I wonder if one day, I'll be able to watch them with someone I love.",
                name="Sam",
                sound=SoundManager.sam
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "I'm sure you will. Everyone deserves someone to share beautiful moments with.",
                name="Alex"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "It's getting cold outside. Come inside and warm up.",
                name="Alex"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "Next time you visit, we can sit together and watch the stars.",
                name="Alex"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "That night, a simple act of kindness turned into a beautiful relationship.",
                name="Narrator"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "Sometimes, the smallest kindness leaves the brightest light in someone's heart.",
                name="Narrator"
            )
        )



    def on_update(self, dt):

        # particle spawning time
        self.starSpawnTimer += dt * self.starEmissionRate

        # generate new star particles
        # below 1.0, stop
        # code might run forever and cause game freeze
        while self.starSpawnTimer >= 1.0:

            # random position in the night sky
            x = random.uniform(120, 880)
            y = random.uniform(430, 490)

            # create ShineParticle using Particle class
            # x,y=0 to stay in same position without moving
            star = ShineParticle(
                x=x,
                y=y,
                speedX=0,
                speedY=0,
                lifetime=random.uniform(1.5, 3.0),
                scale=random.uniform(12, 22)
            )
            # new stars not be updated becoz not in list
            self.starParticles.append(star)

            self.starSpawnTimer -= 1.0

            print("active stars: ", len(self.starParticles))

        # update existing particles on state and lifetime
        # go thru all starts in list
        for star in self.starParticles:
            star.update(dt)

        # remove expired particles
        # prevent particle list growing continuously, improve performance
        self.starParticles = [
            star for star in self.starParticles
            if not star.is_dead
        ]

        # keep original bungalow dialogue
        if not self.dialogueBox.closed:
            self.dialogueBox.update(dt)

        # show button after all bungalow dialogues finish
        # without button, may leave scene before completing
        if self.dialogueBox.closed:
            self.show_back_button()

    def on_draw(self):

        super().on_draw()

        arcade.draw_texture_rect(
            self.background,
            arcade.LBWH(0, 0, 900, 500)
        )

        # draw shine particles
        for star in self.starParticles:
            star.draw()

        # draw dialog
        if not self.dialogueBox.closed:
            self.dialogueBox.draw()

        self.window.default_camera.use()
        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):

        if key == arcade.key.SPACE:

            if not self.dialogueBox.closed:
                self.dialogueBox.on_key_press(
                    key,
                    modifiers
                )
    # enable UI manager
    def on_show_view(self):
        super().on_show_view()

        # start bg music
        Sound.play_bgm(SoundManager.bungalow)
    # disable ui manager when leave
    def on_hide_view(self):
        Sound.stop_bgm()

        super().on_hide_view()

    def show_back_button(self):
        if self.backButtonVisible:
            return

        self.backButtonVisible = True
        self.ui_manager.add(self.backButton)
        # button added or not to prevent duplicate
        if not self.changeEndingButtonVisible:
            self.changeEndingButtonVisible = True
            self.ui_manager.add(self.changeEndingButton)

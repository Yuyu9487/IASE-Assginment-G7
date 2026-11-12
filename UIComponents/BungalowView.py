
import arcade
import BaseView
from pathlib import Path
from UIComponents.CharacterDialog import DialogBox, Dialogue
from SoundManager import SoundManager

class BungalowView(BaseView.BaseView):

    def __init__(self, backgroundColor=arcade.color.BLACK):

        super().__init__(backgroundColor)

        # kitten sound
        self.endingSoundPlayed = False

        # Load bungalow image
        asset_folder = Path("Assets/scene4_object")

        self.background = arcade.load_texture(
            str(asset_folder / "bungalow.PNG")
        )

        # create dialogue
        self.dialogueBox = DialogBox()

        # Add ending dialogues
        self.dialogueBox.addDialog(
            Dialogue(
                "Thank you for helping me earlier!",
                name="Rich Man"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "Because of your kindness, everything turned out well.",
                name="Rich Man"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "Welcome to my home!",
                name="Rich Man"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "My kitten know China KongFu.",
                name="Rich Man"
            )
        )

        self.dialogueBox.addDialog(
            Dialogue(
                "Come I show you",
                name="Rich Man"
            )
        )

    def on_update(self, dt):

        # Update dialogue animation
        if not self.dialogueBox.closed:
            self.dialogueBox.update(dt)

        # play sound once
        if self.dialogueBox.closed and not self.endingSoundPlayed:
            SoundManager.kitten.play()

            self.endingSoundPlayed=True

    def on_draw(self):

        super().on_draw()

        # Draw bungalow background
        arcade.draw_texture_rect(
            self.background,
            arcade.LBWH(0, 0, 900, 500)
        )

        # draw dialog
        if not self.dialogueBox.closed:
            self.dialogueBox.draw()

    def on_key_press(self, key, modifiers):

        # Press SPACE to continue dialogue
        if key == arcade.key.SPACE:

            if not self.dialogueBox.closed:
                self.dialogueBox.on_key_press(
                    key,
                    modifiers
                )

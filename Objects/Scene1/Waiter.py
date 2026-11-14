import arcade
from Objects.Scene1.PersonInteraction import PersonInteraction
from UIComponents.CharacterDialog import Dialogue
from SoundManager import SoundManager


class Waiter(PersonInteraction):
    def __init__(self, x, y,layer, player, dialogueBox, choiceMenu, transition, window):
        super().__init__(
            "Waiter",
            r"Assets\characters\waiter\waiterPlaceHolder.png",
            x, y,layer, player,
            sound=None,
            scale=0.15
        )
        self.window = window
        self.dialogueBox = dialogueBox
        self.choiceMenu = choiceMenu
        self.transition = transition
        self.entering = False

        self.choiceMenu.onSelect = self.enterChoice

    def interact(self):
        if not self.isNearby:
            return

        self.player.movingLeft = False
        self.player.movingRight = False

        self.dialogueBox.addDialog(Dialogue("Welcome to the Gourmet Bar! Would you like to come inside? (Yes will enter Scene 2)",name="Waiter",sound=SoundManager.waiter))
        self.choiceMenu.open()

    def enterChoice(self, choice):
        if choice == "Yes":
            self.transition.start("fadeOut")
            self.entering = True

        elif choice == "No":
            self.dialogueBox.addDialog(Dialogue("Oh, alright! Come back anytime!",name="Waiter",sound=SoundManager.waiter))
            self.dialogueBox.on_key_press(arcade.key.SPACE, 0)

    def update(self,dt):
        super().update(dt)
        if self.transition.isFinished() and self.entering:
            from Scene2 import Scene2
            self.window.show_view(Scene2(arcade.csscolor.LIGHT_PINK))
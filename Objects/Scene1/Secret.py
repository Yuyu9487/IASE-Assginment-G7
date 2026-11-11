import arcade
import BaseView

from Objects.PersonInteraction import PersonInteraction
from UIComponents.CharacterDialog import Dialogue
from SoundManager import SoundManager


class Secret(PersonInteraction):
    def __init__(self, x, y, player, dialogueBox):
        super().__init__(
            "Secret Character",
            r"Assets\characters\secret\sad.png",
            x, y, player,
            sound=None,
            scale=0.35
        )

        self.dialogueBox = dialogueBox

    def interact(self):
        if not self.isNearby:
            return

        self.player.movingLeft = False
        self.player.movingRight = False

        if not BaseView.BaseView.HELPED:
            self.dialogueBox.addDialog(Dialogue("There is a handsome fellow who seems troubled."))
            self.dialogueBox.addDialog(Dialogue("I lost my purse, what am I gonna do?",name="???",sound=SoundManager.loveInterest))
            self.dialogueBox.addDialog(Dialogue("(Maybe I can help him find it!)",name="Sam",sound=SoundManager.sam))

        else:
            self.dialogueBox.addDialog(Dialogue("test",name="Sam",sound=SoundManager.sam))

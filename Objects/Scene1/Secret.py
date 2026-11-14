import arcade
import BaseView

from Objects.Scene1.PersonInteraction import PersonInteraction
from UIComponents.CharacterDialog import Dialogue
from SoundManager import SoundManager
from Objects.Sound import Sound

class Secret(PersonInteraction):
    def __init__(self, x, y, layer, player, dialogueBox):
        super().__init__(
            "Secret Character",
            r"Assets\characters\secret\sad.png",
            x, y, layer,player,
            sound=None,
            scale=0.4
        )
        self.targetHeight = self.height  # displayed height of sad.png at 0.35
        self.isHappy = False
        self.dialogueBox = dialogueBox

    def interact(self):
        if not self.isNearby:
            return

        self.player.movingLeft = False
        self.player.movingRight = False

        if not BaseView.BaseView.FOUND and not BaseView.BaseView.HELPED:
            Sound.play(SoundManager.sad)
            self.dialogueBox.addDialog(Dialogue("There is a handsome fellow who seems troubled."))
            self.dialogueBox.addDialog(Dialogue("I lost my purse, what am I gonna do?",name="???",sound=SoundManager.loveInterest))
            self.dialogueBox.addDialog(Dialogue("(Maybe I can help him find it!)",name="Sam",sound=SoundManager.sam))
        elif BaseView.BaseView.HELPED and not BaseView.BaseView.FOUND: #found and claimed 50
            Sound.play(SoundManager.yippe)
            self.dialogueBox.addDialog(Dialogue("YIPPEEEE! Thanks again!",name="Alex",sound=SoundManager.loveInterest))
        else:
            BaseView.BaseView.FOUND = False
            BaseView.BaseView.HELPED = True
            Sound.play(SoundManager.yippe)
            self.dialogueBox.addDialog(Dialogue("YIPPEEEE! You found my purse!!!",name="???",sound=SoundManager.loveInterest))
            self.dialogueBox.addDialog(Dialogue("Here is a little gift from me, thank you so much!",name="???",sound=SoundManager.loveInterest))
            self.dialogueBox.addDialog(Dialogue("My name is Alex, I live in a mansion around here, see you around!",name="Alex",sound=SoundManager.loveInterest))
            self.dialogueBox.addDialog(Dialogue("(You received RM50 from Alex.)"))
            BaseView.BaseView.MONEY += 50

    def update(self, dt):
        super().update(dt)
        if BaseView.BaseView.HELPED and not self.isHappy:
            self.image_path = r"Assets\characters\secret\happy.png"
            self.loadTexture()
            self.isHappy = True

            


import arcade
import arcade.gui
import BaseView

from UIComponents.CharacterDialog import DialogBox, Dialogue
from UIComponents.Pause import Pause
from UIComponents.Transition import Transition
from Scene1b import Scene1b
from SoundManager import SoundManager


class Scene1a(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        self.pauseMenu = Pause(self.ui_manager)

        self.images = {
            "opening": arcade.load_texture(r"Assets\scenes\Opening.png"),
            "home": arcade.load_texture(r"Assets\scenes\houseIndoor.png"),
            "fridge": arcade.load_texture(r"Assets\scenes\Fridge1.png"),
            "fridge2": arcade.load_texture(r"Assets\scenes\Fridge2.png"),
            "tv": arcade.load_texture(r"Assets\scenes\TvKing.png")
        }

        #list of tuple (image and dialogue)
        self.story = [
            #Opening
            ("opening", Dialogue("In the peaceful neighbourhood of Yuyu City, there lived a boy named Sam.")),
            ("opening", Dialogue("Well... peaceful might not be the best word to describe it.")),
            ("opening", Dialogue("But that's a story for another day.")),

            #Home
            ("home", Dialogue("Sam was an ordinary college student, struggling to make ends meet.")),
            ("home", Dialogue("Assignments, exams, tuition fees, Life was not easy for him.")),
            ("home", Dialogue("And today, Sam was facing his greatest enemy yet.")),
            ("home", Dialogue("Hunger.")),

            ("home", Dialogue("Ughhhh... I'm STARVINGGG!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("I haven't eaten anything since this morning!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("Surely there's SOMETHING in the fridge...",name="Sam", sound=SoundManager.sam)),

            #Fridge
            ("fridge", Dialogue("Sam approached the refrigerator with a glimmer of hope.")),
            ("fridge", Dialogue("He reached for the handle and opened  it...")),

            #fridge2
            ("fridge2", Dialogue("...")),
            ("fridge2", Dialogue("......")),
            ("fridge2", Dialogue("There was nothing.")),
            ("fridge2", Dialogue("Well, almost nothing.")),
            ("fridge2", Dialogue("Nothing but a trapped fly.")),
            ("fridge2", Dialogue("BUZZZZZZZZZZZZZZZ...",name="Fly")),
            ("fridge2", Dialogue("Oiii! You stupid fly! How dare you ate all of my food?!",name="Sam", sound=SoundManager.sam)),
            ("fridge2", Dialogue("The innocent fly was accused of eating all of his food.",)),
            ("fridge2", Dialogue("The fly was not the imposter.",)),

            #home
            ("home", Dialogue("Defeated, Sam closed the refrigerator.")),
            ("home", Dialogue("I'm so hungry...",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("Maybe I should just order something...",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("Wait... how much money do I even have?",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("Sam checked his wallet.")),
            ("home", Dialogue("...")),
            ("home", Dialogue("Oh.",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("I'm broke.",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("With an empty stomach and an empty wallet, Sam sat down to watch television.")),
            ("home", Dialogue("Suddenly, a mysterious figure appeared on the screen.")),

            #tv
            ("tv", Dialogue("Breaking news! Roger The infamous Pirate Prince has been captured!",name="Reporter")),
            ("tv", Dialogue("We are currently broadcasting Roger's last words!",name="Reporter")),
            ("tv", Dialogue("Listen up! Citizens of Yuyu City!",name="Roger",sound=SoundManager.king,speed=20)),
            ("tv", Dialogue("I have hidden countless treassure in your neighbourhood!",name="Roger",sound=SoundManager.king,speed=20)),
            ("tv", Dialogue("RM5, RM10, even RM50 bills!",name="Roger",sound=SoundManager.king,speed=20)),
            ("tv", Dialogue("Whoever finds it shall be the next Pirate King- I meant Pirate Prince!",name="Roger",sound=SoundManager.king,speed=20)),
            ("tv", Dialogue("Now go forth! Find it, if you dare!",name="Roger",sound=SoundManager.king,speed=20)),

            #home
            ("home", Dialogue("Sam stared at the television in disbelief.")),
            ("home", Dialogue("...")),
            ("home", Dialogue("MONEY?!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("HIDDEN MONEY?! RIGHT HERE?!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("THIS IS MY CHANCE!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("If I find that treasure, I can finally afford something to eat!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("Maybe even becoming the next Pirate Prince!",name="Sam", sound=SoundManager.sam)),
            ("home", Dialogue("With newfound determination, Sam prepared to leave his house.")),
            ("home", Dialogue("Little did he know, his journey would be chaotic and silly.")),
            ("home", Dialogue("And perhaps... something much more unexpected."))
        ]

        self.storyIndex = 0 #image index
        self.currentImage = self.story[0][0]

        self.dialogueBox = DialogBox()
        for background, dialogue in self.story: #add dialogue 
            self.dialogueBox.addDialog(dialogue)

        #Transition
        self.transition = Transition()
        self.transition.start("fadeIn")

        #Opening ends at index 2
        self.openingEndIndex = 2

    def on_show_view(self):
        super().on_show_view()

    def on_hide_view(self):
        super().on_hide_view()

    def advanceDialogue(self):
            self.storyIndex += 1
            self.currentImage = self.story[self.storyIndex][0]
            self.dialogueBox.on_key_press(arcade.key.SPACE, 0) #remove completed dialogue

    def nextDialogue(self):
        if self.storyIndex >= len(self.story) - 1: #fade when the last dialogue end
            self.transition.start("fadeOut")
            return

        nextImage = self.story[self.storyIndex + 1][0] #check next image

        if nextImage != self.currentImage and self.currentImage != "fridge":
            self.transition.start("zoom") #play animation except for fridge
        else:
            self.advanceDialogue()

    
    def on_update(self, dt):
        if self.pauseMenu.visible:
            self.pauseMenu.update(dt)
            return
        
        if self.transition.type != None: #update animation
            transitionType = self.transition.type #temp storage to store the transition type
            self.transition.update(dt)

            if transitionType == "zoom" and self.transition.isHalfway():
                self.transition.switched = True #Switch dialogue and background halfway through zoom transition
                self.advanceDialogue()

            if transitionType == "fadeOut" and self.transition.isFinished():
                self.openScene1b()
                return
        else:
            self.dialogueBox.update(dt)

    def on_draw(self):
        super().on_draw()
        self.camera.use()

        arcade.draw_texture_rect( #draw scene
            self.images[self.currentImage],
            arcade.LBWH(0, 0, 900, 500)
        )

        self.dialogueBox.draw()
        self.transition.draw()

        self.window.default_camera.use()
        self.pauseMenu.draw()
        self.ui_manager.draw()

    def on_key_press(self, key, modifiers):
        self.pauseMenu.on_key_press(key, modifiers)

        if self.pauseMenu.visible: #ignore input if the pause is opened
            return

        if self.transition.type != None: #ignore when transition
            return

        if key == arcade.key.SPACE: #ignore if dialogbox opening or close
            if (self.dialogueBox.isAnimatingOpen or self.dialogueBox.isAnimatingClose):
                return
            if self.dialogueBox.doneDialog(): #if done, play next
                self.nextDialogue()
            else:
                self.dialogueBox.on_key_press(key, modifiers)

    def on_key_release(self, key, modifiers):
        return

    def openScene1b(self):
        self.window.show_view(Scene1b(arcade.csscolor.CORNFLOWER_BLUE))


if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1a")
    window.show_view(Scene1a(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()

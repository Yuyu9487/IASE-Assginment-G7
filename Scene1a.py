
import arcade
import arcade.gui
import BaseView

from UIComponents.CharacterDialog import DialogBox, Dialogue
from UIComponents.Pause import Pause
from UIComponents.Transition import Transition
from Scene1b import Scene1b
from SoundManager import SoundManager
from Objects.Sound import Sound


class Scene1a(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)
        

        self.pauseMenu = Pause(self.ui_manager)

        self.sam = {
            "happy": arcade.load_texture(r"Assets\characters\sam\happy.png"),
            "thinking": arcade.load_texture(r"Assets\characters\sam\thinking.png"),
            "sad": arcade.load_texture(r"Assets\characters\sam\sad.png"),
            "weird": arcade.load_texture(r"Assets\characters\sam\weird.png"),
        }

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
            ("opening", Dialogue("In the peaceful neighbourhood of Yuyu City, there lived a boy named Sam."),None),
            ("opening", Dialogue("Well... peaceful might not be the best word to describe it."),None),
            ("opening", Dialogue("But that's a story for another day."),None),

            #Home
            ("home", Dialogue("Sam was an ordinary college student, struggling to make ends meet."),"happy"),
            ("home", Dialogue("Assignments, exams, tuition fees, Life was not easy for him."),"happy"),
            ("home", Dialogue("And today, Sam was facing his greatest enemy yet."),"happy"),
            ("home", Dialogue("Hunger."),"sad"),

            ("home", Dialogue("Ughhhh... I'm STARVINGGG!",name="Sam", sound=SoundManager.sam),"sad"),
            ("home", Dialogue("I haven't eaten anything since this morning!",name="Sam", sound=SoundManager.sam),"sad"),
            ("home", Dialogue("Surely there's SOMETHING in the fridge...",name="Sam", sound=SoundManager.sam),"sad"),

            #Fridge
            ("fridge", Dialogue("Sam approached the refrigerator with a glimmer of hope."),None),
            ("fridge", Dialogue("He reached for the handle and opened  it..."),None),

            #fridge2
            ("fridge2", Dialogue("..."),None),
            ("fridge2", Dialogue("......"),None),
            ("fridge2", Dialogue("There was nothing."),None),
            ("fridge2", Dialogue("Well, almost nothing."),None),
            ("fridge2", Dialogue("Nothing but a trapped fly."),None),
            ("fridge2", Dialogue("BUZZZZZZZZZZZZZZZ...",name="Fly"),None),
            ("fridge2", Dialogue("Oiii! You stupid fly! How dare you ate all of my food?!",name="Sam", sound=SoundManager.sam),None),
            ("fridge2", Dialogue("The innocent fly was accused of eating all of his food.",),None),
            ("fridge2", Dialogue("The fly was not the imposter.",),None),

            #home
            ("home", Dialogue("Defeated, Sam closed the refrigerator."),None),
            ("home", Dialogue("I'm so hungry...",name="Sam", sound=SoundManager.sam),"sad"),
            ("home", Dialogue("Maybe I should just order something...",name="Sam", sound=SoundManager.sam),"thinking"),
            ("home", Dialogue("Wait... how much money do I even have?",name="Sam", sound=SoundManager.sam),"thinking"),
            ("home", Dialogue("Sam checked his wallet."),"thinking"),
            ("home", Dialogue("..."),"thinking"),
            ("home", Dialogue("Oh.",name="Sam", sound=SoundManager.sam),"thinking"),
            ("home", Dialogue("I'm broke.",name="Sam", sound=SoundManager.sam),"sad"),
            ("home", Dialogue("With an empty stomach and an empty wallet, Sam sat down to watch television."),None),
            ("home", Dialogue("Suddenly, a mysterious figure appeared on the screen."),None),

            #tv
            # ("tv", Dialogue("Breaking news! Roger The infamous Pirate Prince has been captured!",name="Reporter"),None),
            # ("tv", Dialogue("We are currently broadcasting Roger's last words!",name="Reporter"),None),
            # ("tv", Dialogue("Listen up! Citizens of Yuyu City!",name="Roger",sound=SoundManager.king,speed=20),None),
            # ("tv", Dialogue("I have hidden countless treassure in your neighbourhood!",name="Roger",sound=SoundManager.king,speed=20),None),
            # ("tv", Dialogue("RM5, RM10, even RM50 bills!",name="Roger",sound=SoundManager.king,speed=20),None),
            # ("tv", Dialogue("Whoever finds it shall be the next Pirate King- I meant Pirate Prince!",name="Roger",sound=SoundManager.king,speed=20),None),
            # ("tv", Dialogue("Now go forth! Find it, if you dare!",name="Roger",sound=SoundManager.king,speed=20),None),

            # TV - Breaking News
            ("tv", Dialogue("BREAKING NEWS! Roger, the infamous Pirate Prince, has finally been captured!", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("After years of terrorizing Yuyu City, his reign of chaos has finally come to an end!", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("His crimes include theft, destruction of public property, and stealing 47 traffic cones.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("Authorities are still investigating what he intended to do with those cones.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("We now bring you a live broadcast of Roger's final words!", name="Reporter", sound=SoundManager.reporter, speed=30), None),

            # Roger's Grand Entrance
            ("tv", Dialogue("AHEM! CAN EVERYONE HEAR ME?!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("YES, WE CAN HEAR YOU!", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("GOOD! I HAVE SOMETHING VERY IMPORTANT TO ANNOUNCE!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Could you please stop shouting? You're standing right beside the microphone.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("I AM A PIRATE! SHOUTING IS PART OF MY JOB!", name="Roger", sound=SoundManager.king, speed=20), None),

            # Hidden Treasure
            ("tv", Dialogue("LISTEN UP, CITIZENS OF YUYU CITY!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("I HAVE HIDDEN COUNTLESS TREASURES THROUGHOUT YOUR NEIGHBOURHOOD!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("RM5! RM10! EVEN RM50 BILLS!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("That's... not exactly what I'd call countless treasure.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("DO YOU KNOW HOW EXPENSIVE GROCERIES ARE THESE DAYS?!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("...Fair point.", name="Reporter", sound=SoundManager.reporter, speed=30), None),

            ("tv", Dialogue("MY TREASURE LIES IN THE MOST UNEXPECTED PLACES!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("INSIDE VENDING MACHINES! EVEN INSIDE TRASH CANS!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Please do not encourage our viewers to rummage through garbage.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("TREASURE HUNTERS MUST BE WILLING TO GET THEIR HANDS DIRTY!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("BUT BE WARNED! SOME TREASURES REQUIRE GREAT SKILL TO UNCOVER!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("ONLY THOSE WITH LEGS OF STEEL SHALL SUCCEED!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Legs of steel?", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("YES! THE LEGENDARY ART OF KICKING!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Sir, are you telling citizens to kick random objects?", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("I PREFER THE TERM 'AGGRESSIVE TREASURE INSPECTION'!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Our legal department would like to clarify that we do not endorse this.", name="Reporter", sound=SoundManager.reporter, speed=30), None),

            ("tv", Dialogue("WHOEVER FINDS MY TREASURE SHALL INHERIT MY LEGENDARY TITLE!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("THEY SHALL BECOME THE NEXT PIRATE KING!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Prince.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("WHAT?", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("You're the Pirate Prince. Not the Pirate King.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("CAN A MAN NOT DREAM?!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("...", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("FINE! THE NEXT PIRATE PRINCE!", name="Roger", sound=SoundManager.king, speed=20), None),

            ("tv", Dialogue("NOW GO FORTH! SEARCH EVERY CORNER OF YUYU CITY!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("CLAIM MY FORTUNE! ACHIEVE YOUR DESTINY!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("AND REMEMBER! NEVER UNDERESTIMATE THE POWER OF YOUR LEGS!", name="Roger", sound=SoundManager.king, speed=20), None),
            ("tv", Dialogue("Now go forth! FIND MY TREASURE, IF YOU DARE!", name="Roger", sound=SoundManager.king, speed=20), None),

            ("tv", Dialogue("And that concludes Roger's final statement.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("Authorities have requested that citizens refrain from kicking public property.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("Especially vending machines.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("Last month, three vending machines were reportedly launched into the atmosphere.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("Investigators are still determining whether this was related to Roger.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("We will now return to our regularly scheduled programming.", name="Reporter", sound=SoundManager.reporter, speed=30), None),
            ("tv", Dialogue("Up next: Local college student survives three days on instant noodles.", name="Reporter", sound=SoundManager.reporter, speed=30), None),

            #home
            ("home", Dialogue("Sam stared at the television in disbelief."),None),
            ("home", Dialogue("..."),None),
            ("home", Dialogue("TREASURE?!",name="Sam", sound=SoundManager.sam),"weird"),
            ("home", Dialogue("HIDDEN TREASURE?! NOW!? RIGHT HERE?!",name="Sam", sound=SoundManager.sam),"weird"),
            ("home", Dialogue("THIS IS MY CHANCE!",name="Sam", sound=SoundManager.sam),"weird"),
            ("home", Dialogue("If I find that treasure, I can finally afford something to eat!",name="Sam", sound=SoundManager.sam),"weird"),
            ("home", Dialogue("Maybe even becoming the next Pirate Prince!",name="Sam", sound=SoundManager.sam),"weird"),
            ("home", Dialogue("With newfound determination, Sam prepared to leave his house."),None),
            ("home", Dialogue("Little did he know, his journey would be chaotic and silly."),None),
            ("home", Dialogue("And perhaps... something much more unexpected."),None)
        ]

        self.storyIndex = 0 #image index
        self.currentImage = self.story[0][0]
        self.samExpression = self.story[0][2]

        self.dialogueBox = DialogBox()

        for background, dialogue, expression in self.story: #add dialogue 
            self.dialogueBox.addDialog(dialogue)

        #Transition
        self.transition = Transition()
        self.transition.start("fadeIn")

        #Opening ends at index 2
        self.openingEndIndex = 2

    def on_show_view(self):
        super().on_show_view()
        Sound.play_bgm(SoundManager.home)

    def on_hide_view(self):
        super().on_hide_view()

    def advanceDialogue(self):
        self.storyIndex += 1
        previousImage = self.currentImage
        self.currentImage = self.story[self.storyIndex][0]
        self.samExpression = self.story[self.storyIndex][2]
        #change bgm
        if previousImage != self.currentImage:
            if self.currentImage == "tv":
                Sound.play_bgm(SoundManager.tv)
            else:
                Sound.play_bgm(SoundManager.home)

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

        if self.samExpression is not None: #draw sam expression
            texture = self.sam[self.samExpression]

            height = 500
            width = texture.width / texture.height * height

            arcade.draw_texture_rect(
                texture,
                arcade.XYWH(450, 300, width, height)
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

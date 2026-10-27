import arcade
from SoundManager import SoundManager

arcade.load_font(
    r"Assets\fonts\Lato-Regular.ttf"
)
class Dialogue():
    def __init__(self, text, textColor = (104,71,53), name = None, nameColor = arcade.color.BLACK, size = 26, speed = 30, sound = SoundManager.narrator):
        self.text = text 
        self.name = name 
        self.textColor = textColor 
        self.nameColor = nameColor
        self.textSize = size
        self.textSpeed = speed
        self.sound = sound
        
class DialogBox(arcade.View):
    def __init__(self):
        super().__init__()
        self.dialogueList = [] ; Dialogue #dialogue queue
        self.currentDialogue = None ; Dialogue #current dialogue
        self.index = 0 #index of char at the dialogue
        self.font = "Lato"
        self.textTimer = 0
        self.bgColor = 255,241,214
        self.outlineColor = 104,71,53
        self.dialogueBoxPath = arcade.load_texture(r"Assets\dialogue\DialogueBox.png")
        self.nameBoxPath = arcade.load_texture(r"Assets\dialogue\NameBox3.png")

        self.dialogueWidth = 850
        self.dialogueHeight = 150

        self.left = 25
        self.bottom = 25
        self.top = self.bottom + self.dialogueHeight
        self.right = self.left + self.dialogueWidth

        self.maxAnimationTime = 0.4
        self.currentAnimationTime = 0.0
        self.isAnimatingOpen = False #when true, play open box animation
        self.isAnimatingClose = False
        self.closed = True

    def doneDialog(self):
        if self.currentDialogue != None:
            if self.index >= len(self.currentDialogue.text):
                return True
            else:
                return False

    def addDialog(self,dialogue):
        self.dialogueList.append(dialogue)
        if self.closed: #reopen the dialogue box in case it closed
            self.loadDialog()
            

    def loadDialog(self):
        if len(self.dialogueList) == 0: #if no dialog, close the box
            self.currentDialogue = None
            self.isAnimatingClose = True
            return

        self.currentDialogue = self.dialogueList[0] #load
        self.index = 0
        self.textTimer = 0
        self.isAnimatingOpen = True
        self.closed = False

    def on_key_press(self, key, m):
        if self.closed or self.isAnimatingOpen or self.isAnimatingClose:
            return #ignore if box opening or closing or closed
        
        if key == arcade.key.SPACE:
            if self.doneDialog() == False:
                self.index = len(self.currentDialogue.text) #load all text
            else:
                self.dialogueList.pop(0) #load next dialogue
                self.loadDialog()

    def update(self, delta_time):
        if self.isAnimatingOpen:
            self.currentAnimationTime += delta_time #make box bigger

            if self.currentAnimationTime >= self.maxAnimationTime:
                self.currentAnimationTime = self.maxAnimationTime
                self.isAnimatingOpen = False

        elif self.isAnimatingClose:
            self.currentAnimationTime -= delta_time

            if self.currentAnimationTime <= 0:
                self.currentAnimationTime = 0.0
                self.isAnimatingClose = False
                self.closed = True
                self.currentDialogue = None
                return

        if self.currentDialogue != None and not self.isAnimatingOpen: #only show when open fully
            if self.doneDialog(): #if already displayed all text in the current, dont do anything
                return

            self.textTimer += delta_time * self.currentDialogue.textSpeed
            newChars = int(self.textTimer) #get integer so no decimal

            if newChars > 0:
                self.index = min(
                    self.index + newChars, 
                    len(self.currentDialogue.text) #if total is smaller, set index to the end, prevent out of bounds
                )
                if self.currentDialogue.text[self.index-1] in ",.!?":
                    self.textTimer -= 15 #short pause for not words
                if self.currentDialogue.text[self.index-1] != " ": #play sound except for space
                    SoundManager.play_something(self.currentDialogue.sound)

                self.textTimer -= newChars #keep decimal so dont lose accumulated time

    def on_draw(self):
        self.clear()
        self.draw()

    def getRecbyTime(self):
        scale = min(self.currentAnimationTime / self.maxAnimationTime,1)   # 0.0 - 1.0
        left = self.left + self.dialogueWidth / 2 * (1-scale)
        bottom = self.bottom + self.dialogueHeight / 2 * (1-scale)
        width = self.dialogueWidth * scale
        height = self.dialogueHeight * scale

        return left, bottom, width, height

    def draw(self):
        if self.closed: #if closed, dont display
            return
        else:
            left, bottom, width, height = self.getRecbyTime()
            arcade.draw_texture_rect(
                self.dialogueBoxPath,
                arcade.LBWH(left,bottom,width,height)
            )

            # arcade.draw_lbwh_rectangle_filled(
            #     left,bottom,
            #     width, height,
            #     self.bgColor
            # )
            
            # arcade.draw_lbwh_rectangle_outline(
            #     left,bottom,
            #     width, height,
            #     self.outlineColor,
            #     border_width=4
            # )

            if self.currentDialogue != None:
                visibleText = self.currentDialogue.text[:self.index] #only show from start till index

                arcade.draw_text(
                    visibleText,
                    self.left+50,
                    self.top-70,
                    self.currentDialogue.textColor,
                    font_name=self.font,
                    font_size=self.currentDialogue.textSize,
                    width=self.dialogueWidth - 50,
                    multiline=True,
                )

                if self.currentDialogue.name != None: #if got name, print name
                    # arcade.draw_lbwh_rectangle_filled(
                    #     self.left+25,self.top+25,
                    #     60+len(self.currentDialogue.name)*10, 50,
                    #     self.bgColor
                    # )
        
                    # arcade.draw_lbwh_rectangle_outline(
                    #     self.left+25,self.top+25,
                    #     60+len(self.currentDialogue.name)*10, 50,
                    #     self.outlineColor,
                    #     border_width=4
                    # )

                    arcade.draw_texture_rect(
                        self.nameBoxPath,
                        arcade.LBWH(self.left+25,self.top+25,
                        150, 50)
                    )

                    arcade.draw_text(
                        self.currentDialogue.name,
                        self.left+25+150/2,
                        self.top+35,
                        self.bgColor,
                        font_name=self.font,
                        font_size=20,
                        anchor_x="center",
                        anchor_y="bottom"
                    )
       

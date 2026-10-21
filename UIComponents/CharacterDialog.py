import arcade
class Dialogue():
    def __init__(self, text, color = arcade.color.BLACK, size = 20, speed = 50):
        self.text = text
        self.index = 0
        self.charColor = color
        self.charSize = size
        self.charSpeed = speed
        
class DialogBox(arcade.View):

    def __init__(self):
        super().__init__()
        self.dialogueList = [] #dialogue queue
        self.currentDialogue = None #current dialogue
        self.index = 0 #index of char at the dialogue
        self.font = "Quicksand"
        self.charTimer = 0
        self.bgColor = arcade.color.WHITE
        self.outlineColor = arcade.color.BLACK

        self.dialogueWidth = 850
        self.dialogueHeight = 125

        self.left = 25
        self.bottom = 25
        self.top = self.bottom + self.dialogueHeight
        self.right = self.left + self.dialogueWidth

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
        if len(self.dialogueList) == 0:
            self.currentDialogue = None
            self.closed = True
            return

        self.currentDialogue = self.dialogueList[0]
        self.index = 0
        self.charTimer = 0
        self.closed = False


    def on_key_press(self, key, m):
        if self.closed:
            return #ignore if the box closed
        
        if key == arcade.key.SPACE:
            if self.doneDialog() == False:
                self.index = len(self.currentDialogue.text) #load all text
            else:
                self.dialogueList.pop(0) #load next dialogue
                self.loadDialog()

    def update(self, delta_time):
        if self.currentDialogue != None:
            if self.doneDialog():
                return

            self.charTimer += delta_time * self.currentDialogue.charSpeed
            newChars = int(self.charTimer)

            if newChars > 0:
                self.index = min(
                    self.index + newChars,
                    len(self.currentDialogue.text)
                )
                self.charTimer -= newChars

    def on_draw(self):
        self.clear()
        self.draw()

    def draw(self):
        if self.closed:
            return
        else:
            arcade.draw_lbwh_rectangle_filled(
                self.left,self.bottom,
                self.dialogueWidth, self.dialogueHeight,
                self.bgColor
            )

            arcade.draw_lbwh_rectangle_outline(
                self.left,self.bottom,
                self.dialogueWidth, self.dialogueHeight,
                self.outlineColor,
                border_width=3
            )

            visibleText = self.currentDialogue.text[:self.index]

            arcade.draw_text(
                visibleText,
                self.left+50,
                self.bottom+75,
                self.currentDialogue.charColor,
                font_name=self.font,
                font_size=self.currentDialogue.charSize,
                width=self.dialogueWidth - 100,
                multiline=True
            )
       

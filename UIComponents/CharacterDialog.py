import arcade
arcade.load_font(
    r"Assets\fonts\Lato-Regular.ttf"
)
class Dialogue():
    def __init__(self, text, textColor = arcade.color.BLACK, name = None, nameColor = arcade.color.BLACK, size = 26, speed = 60):
        self.text = text
        self.name = name
        self.textColor = textColor
        self.nameColor = nameColor
        self.textSize = size
        self.textSpeed = speed
        
class DialogBox(arcade.View):
    def __init__(self):
        super().__init__()
        self.dialogueList = [] ; Dialogue#dialogue queue
        self.currentDialogue = None ; Dialogue#current dialogue
        self.index = 0 #index of char at the dialogue
        self.font = "Lato"
        self.textTimer = 0
        self.bgColor = arcade.color.WHITE
        self.outlineColor = arcade.color.BLACK

        self.dialogueWidth = 850
        self.dialogueHeight = 150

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
        if len(self.dialogueList) == 0: #if no dialog, close the box
            self.currentDialogue = None
            self.closed = True
            return

        self.currentDialogue = self.dialogueList[0] #load
        self.index = 0
        self.textTimer = 0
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
            if self.doneDialog(): #if already displayed all text in the current, dont do anything
                return

            self.textTimer += delta_time * self.currentDialogue.textSpeed
            newChars = int(self.textTimer) #get integer so no decimal

            if newChars > 0:
                self.index = min(
                    self.index + newChars, 
                    len(self.currentDialogue.text) #if total is smaller, set index to the end, prevent out of bounds
                )
                self.textTimer -= newChars #keep decimal so dont lose accumulated time

    def on_draw(self):
        self.clear()
        self.draw()

    def draw(self):
        if self.closed: #if closed, dont display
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
                arcade.draw_lbwh_rectangle_filled(
                    self.left,self.top,
                    40+len(self.currentDialogue.name)*10, 30,
                    self.bgColor
                )
    
                arcade.draw_lbwh_rectangle_outline(
                    self.left,self.top,
                    40+len(self.currentDialogue.name)*10, 30,
                    self.outlineColor,
                    border_width=3
                )

                arcade.draw_text(
                    self.currentDialogue.name,
                    self.left+10,
                    self.top,
                    self.currentDialogue.nameColor,
                    font_name=self.font,
                    font_size=20,
                    anchor_y="bottom"
                )
       

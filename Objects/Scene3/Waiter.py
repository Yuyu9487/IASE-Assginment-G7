from Objects.ImageObject import ImageObject
from Objects.Scene3.Food import Food
from SoundManager import SoundManager
from UIComponents.CharacterDialog import Dialogue

class Waiter(ImageObject):
    def __init__(self, center_x : float, center_y : float, startx : int, endx : int, tablePoint : tuple, dialogBox):
        super().__init__("Waiter", r"Assets/characters/waiter/waiterPlaceHolder.png", center_x, center_y, 800, 1100, 5)
        self.food : Food = None
        self.startx = startx
        self.endx = endx
        self.tablePoint = tablePoint
        self.speed = 20
        self.dialogueBox = dialogBox

        # 0 = stop, 1 = walk to table, 2 = put food and talk, 3 = walk back
        # 4 = wait for food finish, 5 = walk to table, 6 = take away food and walk back
        self.phase = 0

    def isReady(self):
        return self.phase == 0

    def isTakingAwayFood(self):
        return self.phase == 5 or self.phase == 6

    def talk(self):
        self.dialogueBox.addDialog(Dialogue("Enjoy you dinner!",name="Waiter",sound=SoundManager.waiter))

    def provideFood(self, food):
        if self.isReady:
            self.food = food
            self.phase = 1
            return True
        return False

    def takeAwayFood(self):
        self.phase = 5

    def foodFollowHand(self):
        self.food.position = (self.position[0], self.tablePoint[1])

    def update(self, delta):
        match self.phase:
            # provide food
            case 1:
                self.center_x += self.speed * delta
                if self.center_x >= self.endx:
                    self.center_x = self.endx
                    self.phase += 1
                self.foodFollowHand()
            case 2:
                self.talk()
                self.phase += 1
            case 3:
                self.center_x -= self.speed * delta
                if self.center_x <= self.startx:
                    self.center_x = self.startx
                    self.phase += 1

            # take away food
            case 5:
                self.center_x += self.speed * delta
                if self.center_x >= self.endx:
                    self.center_x = self.endx
                    self.phase += 1
            case 6:
                self.center_x -= self.speed * delta
                if self.center_x <= self.startx:
                    self.center_x = self.startx
                    self.phase = 0
                self.foodFollowHand()

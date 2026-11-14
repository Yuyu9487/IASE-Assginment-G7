from Objects.ImageObject import ImageObject
from Objects.Scene3.WaiterHand import WaiterHand
from Objects.Scene3.Food import Food

class Waiter(ImageObject):
    def __init__(self, center_x : float, center_y : float, startx : int, endx : int, tablePoint : tuple):
        super().__init__("Waiter", r"Assets/characters/waiter_noArm.png", center_x, center_y, 280, 995, 5)
        self.food : Food = None
        self.hand = WaiterHand(center_x, center_y)
        self.startx = startx
        self.endx = endx
        self.tablePoint = tablePoint
        self.speed = 20

        # 0 = stop, 1 = walk to table, 2 = put food and talk, 3 = walk back
        # 4 = wait for food finish, 5 = walk to table, 6 = take away food, 7 = walk back
        self.phase = 0

    def isReady(self):
        return self.phase == 0

    def provideFood(self, food):
        if self.isReady:
            self.food = food
            self.phase += 1
            return True
        return False

    def takeAwayFood(self):
        self.phase = 5

    def foodFollowHand(self):
        self.food.position = 

    def update(self, delta):
        match self.phase:
            # provide food
            case 1:
                self.center_x += self.speed * delta
                if self.center_x >= self.endx:
                    self.center_x = self.endx
                    self.phase += 1
            case 2:
                pass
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
                pass
            case 7:
                self.center_x -= self.speed * delta
                if self.center_x <= self.startx:
                    self.center_x = self.startx
                    self.phase = 0

from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.Waiter import Waiter
from Objects.Scene3.DinnerTable import DinnerTable
from Objects.Scene3.Food import Food
from Objects.Scene3.Fork import Fork
from Objects.Scene3.SpaghettiBolognese import SpaghettiBolognese

class DinnerManager():
    def __init__(self, objectsManager: ObjectsManager, center_x, center_y, screen_x, screen_y, doneDinner, dialogBox):
        self.objectsManager = objectsManager
        self.doneDinner = doneDinner
        self.table = DinnerTable(center_x, center_y - 80)
        self.dialogBox = dialogBox
        self.waiter = Waiter(center_x - screen_x - 300, center_y, center_x - screen_x - 300, center_x, self.table.getDinnerPoint(), self.dialogBox)
        self.currentFood : Food = None
        self.fork = Fork(self.table.getDinnerPoint()[0] + 200, self.table.getDinnerPoint()[1], self.objectsManager)
        self.orderList : list

        self.objectsManager.addObject(self.waiter)
        self.objectsManager.addObject(self.table)
        self.objectsManager.addObject(self.fork)

        self.providingFood = False
        self.eatPoint = (center_x, center_y - screen_y / 2 + 40)
        self.canEat = False

        self.orderListIndex = 0
        # current ordered food count
        self.count = 0

    def startDinner(self, orderList : list):
        self.orderList = orderList
        self.providingFood = True
        self.canEat = False
        self.finish = False
        self.count = 0

    def getOrderedFood(self):
        name, count, price = "", 0, 0.0
        while count < 1:
            name, count, price = self.orderList[self.orderListIndex]
        
        match name:
            case "SpaghettiBolognese":
                self.currentFood = SpaghettiBolognese()
            case _:
                self.currentFood = None
        if self.currentFood is not None:
            self.count += 1
            self.providingFood = True

            # reset count and move to next ordered food
            if self.count >= count:
                self.orderListIndex += 1
                self.count = 0
        else:
            self.orderListIndex += 1

    def update(self, delta):
        if self.waiter is not None:
            # start provide food
            if self.providingFood and self.currentFood is None:
                self.getOrderedFood()
                if self.currentFood is None:
                    return
                else:
                    self.waiter.provideFood(self.currentFood)
                    self.canEat = True
            # if food finish then takeAway food
            elif self.providingFood and self.currentFood is not None and self.currentFood.isFinish():
                # clean all things
                if self.waiter.isReady():
                    self.currentFood = None
                    self.waiter.food = None
                    self.objectsManager.interactable_objects.remove(self.currentFood)
                    self.canEat = False
                # call waiter take away food
                elif not self.waiter.isTakingAwayFood():
                    self.waiter.takeAwayFood()
        if self.canEat:
            if self.fork.hasFoodPiece and self.fork.foodPiece.check_collide_with_point(self.eatPoint[0], self.eatPoint[1]):
                pass
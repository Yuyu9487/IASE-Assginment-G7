from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.Waiter import Waiter
from Objects.Scene3.DinnerTable import DinnerTable
from Objects.Scene3.Dinnerware import Dinnerware
from Objects.Scene3.Food import Food
from Objects.Scene3.Fork import Fork
from Objects.Scene3.SpaghettiBolognese import SpaghettiBolognese
from Objects.Scene3.WaterCup import WaterCup

class DinnerManager():
    def __init__(self, objectsManager: ObjectsManager, center_x, center_y, screen_x, screen_y, doneDinner, dialogBox):
        self.objectsManager = objectsManager
        self.doneDinner = doneDinner
        self.table = DinnerTable(center_x, center_y - 80)
        self.dialogBox = dialogBox
        self.waiter = Waiter(center_x - screen_x, center_y - 50, center_x - screen_x, center_x, self.table.getDinnerPoint(), self.dialogBox)
        self.currentFood : Food = None
        self.fork = Fork(self.table.getDinnerPoint()[0] + 200, self.table.getDinnerPoint()[1], self.objectsManager)
        self.orderList : list

        self.objectsManager.addObject(self.waiter)
        self.objectsManager.addObject(self.table)
        self.objectsManager.addObject(self.fork)

        self.running = False
        self.eatPoint = (center_x, center_y - screen_y / 2 + 40)
        self.canEat = False

        self.orderListIndex = 0
        # current ordered food count
        self.count = 0

    def startDinner(self, orderList : list):
        if len(orderList) < 1:
            self.endDinner()
            return
        self.orderList = orderList
        self.running = True
        self.canEat = False
        self.finish = False
        self.orderListIndex = 0
        self.count = 0
        print("-- Start providing food.")

    def endDinner(self):
        self.orderList = None
        self.running = False
        self.canEat = False
        self.finish = False
        self.orderListIndex = 0
        self.count = 0
        print("-- End Dinner.")
        self.doneDinner()

    def getOrderedFood(self):
        if self.orderListIndex >= len(self.orderList):
            self.currentFood = None
            return
        name, count, price = self.orderList[self.orderListIndex]
        while count < 1:
            self.orderListIndex += 1
            name, count, price = self.orderList[self.orderListIndex]
        
        match name:
            case "SpaghettiBolognese":
                self.currentFood = SpaghettiBolognese(self.objectsManager, 0, 0)
            case "Water":
                self.currentFood = WaterCup(self.objectsManager, 0, 0, (80, 180, 230))
            case _:
                self.currentFood = None
        if self.currentFood is not None:
            self.count += 1

            # reset count and move to next ordered food
            if self.count >= count:
                self.orderListIndex += 1
                self.count = 0
        else:
            self.orderListIndex += 1

    def update(self, delta):
        if not self.running:
            return
        if self.waiter is not None:
            # start provide food
            if self.currentFood is None:
                self.getOrderedFood()
                print("-- Getting food.")
                if self.currentFood is None:
                    self.endDinner()
                    return
                else:
                    self.objectsManager.addObject(self.currentFood)
                    self.waiter.provideFood(self.currentFood)
                    self.canEat = True
            # if food finish then takeAway food
            elif self.currentFood is not None and self.currentFood.isFinish():
                # clean all things
                if self.waiter.isReady():
                    self.objectsManager.interactable_objects.remove(self.currentFood)
                    self.currentFood = None
                    self.waiter.food = None
                    self.canEat = False
                # call waiter take away food
                elif not self.waiter.isTakingAwayFood():
                    self.waiter.takeAwayFood()

        # Eat Food
        if self.canEat:
            if isinstance(self.currentFood, WaterCup) and self.currentFood.check_collide_with_point(self.eatPoint[0], self.eatPoint[1]):
                self.currentFood.progress(None)
            elif self.fork.hasFoodPiece() and self.fork.foodPiece.check_collide_with_point(self.eatPoint[0], self.eatPoint[1]):
                self.fork.eatFoodPiece()

        # Get Food Piece Progress
        dargedObj = self.objectsManager.dragedObject
        if self.currentFood is not None and not self.currentFood.isFinish() and isinstance(dargedObj, Dinnerware):
            dinnerware : Dinnerware = dargedObj
            if not dinnerware.hasFoodPiece() and self.currentFood.check_collide_with_object(dinnerware):
                self.currentFood.progress(dinnerware)
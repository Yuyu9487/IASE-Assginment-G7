from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.Waiter import Waiter
from Objects.Scene3.DinnerTable import DinnerTable
from Objects.Scene3.Food import Food
from Objects.Scene3.SpaghettiBolognese import SpaghettiBolognese

class DinnerManager():
    def __init__(self, objectsManager: ObjectsManager, center_x, center_y, screen_x, screen_y):
        self.objectsManager = objectsManager
        self.table = DinnerTable(center_x, center_y)
        self.waiter = Waiter(center_x - screen_x, center_y, center_x - screen_x, center_x, self.table.getDinnerPoint())
        self.currentFood : Food = None
        self.orderList : list

        self.objectsManager.addObject(self.waiter)
        self.objectsManager.addObject(self.waiter.hand)
        self.objectsManager.addObject(self.waiter.hand.finger)
        self.objectsManager.addObject(self.table)

        self.providingFood = False
        self.canEat = False
        self.finish = False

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
        if self.providingFood:
            self.getOrderedFood()
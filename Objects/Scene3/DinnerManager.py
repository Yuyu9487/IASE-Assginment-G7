from Objects.Scene3.Food import Food
from Objects.Scene3.SpaghettiBolognese import SpaghettiBolognese
from Objects.ObjectsManager import ObjectsManager

class DinnerManager():
    def __init__(self, objectsManager: ObjectsManager, center_x, center_y, screen_x, screen_y):
        self.objectsManager = objectsManager
        self.waiter = None
        self.table = DinnerTable()
        self.orderList : list

    def startDinner(self, orderList : list):
        self.orderList = orderList
        for name, count, price in self.orderList:
            for i in range(int(count)):
                food : Food
                match name:
                    case "SpaghettiBolognese":
                        food = SpaghettiBolognese()
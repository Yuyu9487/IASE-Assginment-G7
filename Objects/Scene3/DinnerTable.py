from Objects.ImageObject import ImageObject

class DinnerTable(ImageObject):
    def __init__(self, center_x : float, center_y : float):
        super().__init__("Dinner Table", r"Assets/Scene3_Object/Table.png", center_x, center_y, 700, 520, 6)

    def getDinnerPoint(self):
        return (self.center_x, self.center_y + self.obj_size[1] / 6 + 40)
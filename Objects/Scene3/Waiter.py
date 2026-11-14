from Objects.ImageObject import ImageObject
from PIL import Image
import Images.img_transform as img_t

class Waiter(ImageObject):
    def __int__(self, center_x : float, center_y : float):
        super().__init__("Dinner Table", r"Assets/Scene3_Object/Table.png", center_x, center_y, 923, 745, 5)

    def getDinnerPoint(self):
        return (self.center_x, self.center_y + self.obj_size[1] / 6)
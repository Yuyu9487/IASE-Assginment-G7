from Objects.animationObject import animationObject

class Ball(animationObject):
  def __init__(self,  x : float, y : float, w : float, h: float):
        super().__init__("Ball", "Assets/Scene2_Object/Ball.png", x, y, w, h)

class Chair(animationObject):
  def __init__(self, x: float, y: float, w: float, h: float):
      super().__init__("Chair", "Assets/Scene2_Object/Chair.png", x, y, w, h)
      
class Table(animationObject):
  def __init__(self, x: float, y: float, w: float, h: float):
      super().__init__("Table", "Assets/Scene2_Object/Table.png", x, y, w, h)

class Window(animationObject):
    def __init__(self, x: float, y: float, w: float, h: float):
        super().__init__("Window", "Assets/Scene2_Object/Window.png", x, y, w, h)

class Lamp(animationObject):
    def __init__(self, x: float, y: float, w: float, h: float):
        super().__init__("Lamp", "Assets/Scene2_Object/Lamp.png", x, y, w, h)

class Character(animationObject):
    def __init__(self, x: float, y: float, w: float, h: float):
        super().__init__("Character", "Assets/Scene2_Object/Character.png", x, y, w, h)

class Bookshelf(animationObject):
    def __init__(self, x: float, y: float, w: float, h: float):
        super().__init__("Bookshelf", "Assets/Scene2_Object/Bookshelf.png", x, y, w, h)

class Candle(animationObject):
    def __init__(self, x: float, y: float, w: float, h: float):
        super().__init__("Candle", "Assets/Scene2_Object/Candle.png", x, y, w, h)



from Objects.animationObject import animationObject

class Ball(animationObject):
  def __init__(self,  x : float, y : float, w : float, h: float):
        super().__init__("Ball", "walk0-removebg-preview", x, y, w, h)
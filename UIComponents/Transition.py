
import arcade

class Transition: #to use transition, create transition first then use start(), like start("zoom") or fadeIn and fadeOut
    def __init__(self, width=900, height=500, duration=1.2):
        self.width = width
        self.height = height
        self.duration = duration
        self.progress = 0

        self.type = None #transition type
        self.timer = 0
        self.switched = False #made so can run things during the zoom transition

    def start(self, transitionType):
        self.type = transitionType
        self.timer = 0
        self.progress = 0
        self.switched = False

    def update(self, dt):
        if self.type == None:
            return
        self.timer += dt
        self.progress = min(self.timer / self.duration, 1.0)

        if self.progress >= 1.0: 
            self.finish()

    def isHalfway(self): #for zoom transition to run thing before shrinking, rmb to set switched = true
        return self.type != None and self.progress >= 0.5 and not self.switched

    def isFinished(self):
        return self.progress >= 1.0

    def finish(self):
        self.type = None

    def draw(self):
        if self.type == None:
            return
        
        if self.type == "zoom":
            if self.progress < 0.5:
                scale = self.progress * 2 #draw bigger to cover whole screen
            else:
                scale = (1-self.progress) * 2 #shrink

            arcade.draw_circle_filled(
                self.width / 2,
                self.height / 2,
                1100 * scale,
                arcade.color.BLACK
            )

        elif self.type == "fadeIn":
            alpha = int(255 * (1-self.progress))
            arcade.draw_lbwh_rectangle_filled(
                0, 0,
                self.width, self.height,
                (0,0,0,alpha)
            )

        elif self.type == "fadeOut":
            self.fadeOutSwitched = True
            alpha = int(255 * self.progress)
            arcade.draw_lbwh_rectangle_filled(
                0, 0,
                self.width, self.height,
                (0,0,0,alpha)
            )

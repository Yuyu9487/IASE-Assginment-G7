
import arcade

class Button:
    def __init__(self, text, x, y, width, height, textColor = (255, 241, 214), buttonColor = (104, 71, 53), hoverColor = (200, 149, 75), hover_sound=None):
        self.text = text #Button text
        self.textColor = textColor
        self.buttonColor = buttonColor
        self.hoverColor = hoverColor
        self.x = x
        self.y = y

        self.width = width
        self.height = height

        self.hover_sound = hover_sound
        self.hovered = False

        #size multiplier
        self.scale = 1.0 #current
        self.target_scale = 1.0

    def update_hover(self, mouse_x, mouse_y):
        #Check whether mouse is inside the button
        inside = (
            abs(mouse_x - self.x) <= self.width / 2 #check is mouse x is inside
            and abs(mouse_y - self.y) <= self.height / 2 #check if mouse y is inside
        )

        #Play sound
        if inside and not self.hovered:
            if self.hover_sound is not None:
                arcade.play_sound(self.hover_sound)

        self.hovered = inside #true when both x,y is inside
        if (self.hovered): #set size
            self.target_scale = 1.1
        else:
            self.target_scale = 1.0

    def update(self, delta_time):
        #enlarge and shrink the button to the target
        speed = 5

        if self.scale < self.target_scale:
            self.scale = min(
                self.scale + speed * delta_time,
                self.target_scale
            )

        elif self.scale > self.target_scale:
            self.scale = max(
                self.scale - speed * delta_time,
                self.target_scale
            )

    def draw(self):
        width = self.width * self.scale
        height = self.height * self.scale

        #hoverColor border draw a rectangle beneath the button so make it glow
        if self.hovered:
            arcade.draw_rect_filled(
                arcade.XYWH(self.x, self.y, width + 8, height + 8),
                self.hoverColor
            )

        #button
        arcade.draw_rect_filled(
            arcade.XYWH(self.x, self.y, width, height),
            self.buttonColor
        )
        
        #Button text
        arcade.draw_text(
            self.text,
            self.x,
            self.y,
            self.textColor,
            font_size=22,
            anchor_x="center",
            anchor_y="center"
        )

        if self.hovered: #make hovered button brighter
            arcade.draw_rect_filled(
                arcade.XYWH(self.x, self.y, width, height),
                (255,255,255,50)
            )

    def is_clicked(self, mouse_x, mouse_y):
        return (
            abs(mouse_x - self.x) <= self.width / 2 #check x and y in button or not
            and abs(mouse_y - self.y) <= self.height / 2
        )

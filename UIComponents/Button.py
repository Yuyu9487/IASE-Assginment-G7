
import arcade
import arcade.gui

from Objects.Sound import Sound

arcade.load_font(r"Assets\fonts\LowresPixel-Regular.otf")

class Button(arcade.gui.UIFlatButton):
    def __init__(self, text, x, y, width, height,textColor=(255, 241, 214),buttonColor=(104, 71, 53),hoverColor=(200, 149, 75),hover_sound=None):
        self.baseWidth = width
        self.baseHeight = height

        self.hover_sound = hover_sound
        self.wasHovered = False

        self.scale = 1.0
        self.target_scale = 1.0

        self.centerX = x
        self.centerY = y

        normal = arcade.gui.UIFlatButton.UIStyle(
            font_size=22,
            font_name="Lower Pixel",
            font_color=(*textColor, 255),
            bg=(*buttonColor, 255),
            border=None,
            border_width=0
        )

        hover = arcade.gui.UIFlatButton.UIStyle(
            font_size=22,
            font_name="Lower Pixel",
            font_color=(*textColor, 255),
            bg=(130, 92, 66, 255),
            border=(*hoverColor, 255),
            border_width=4
        )

        pressed = arcade.gui.UIFlatButton.UIStyle(
            font_size=22,
            font_name="Lower Pixel",
            font_color=(*textColor, 255),
            bg=(*hoverColor, 255),
            border=(*hoverColor, 255),
            border_width=4
        )

        super().__init__(
            x=x - width / 2,
            y=y - height / 2,
            width=width,
            height=height,
            text=text,
            style={
                "normal": normal,
                "hover": hover,
                "press": pressed,
                "disabled": normal
            }
        )

    def update(self, dt):
        # Play sound only when mouse enters
        if self.hovered and not self.wasHovered:
            if self.hover_sound is not None:
                Sound.play(self.hover_sound)

        self.wasHovered = self.hovered

        # Smoothly enlarge on hover
        self.target_scale = 1.1 if self.hovered else 1.0

        speed = 5.0

        if self.scale < self.target_scale:
            self.scale = min(
                self.scale + speed * dt,
                self.target_scale
            )

        elif self.scale > self.target_scale:
            self.scale = max(
                self.scale - speed * dt,
                self.target_scale
            )

        # Resize while keeping the center unchanged
        newWidth = self.baseWidth * self.scale
        newHeight = self.baseHeight * self.scale

        if (
            abs(self.width - newWidth) > 0.001
            or abs(self.height - newHeight) > 0.001
        ):
            self.rect = arcade.XYWH(
                self.centerX,
                self.centerY,
                newWidth,
                newHeight
            )
            self.trigger_render()

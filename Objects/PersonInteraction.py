
import arcade
import Images.img_transform as img_t

from Objects.InteractableObject import InteractableObject
from Objects.Sound import Sound

arcade.load_font(r"Assets\fonts\LowresPixel-Regular.otf")

COFFEE = arcade.types.Color(104, 71, 53)
CREAM = arcade.types.Color(255, 241, 214)


class PersonInteraction(InteractableObject):
    def __init__(self, name, image_path, x, y,player, sound=None, interactionRange=100,onInteract=None,scale=1.0):
        self.imageScale = scale
        texture = arcade.load_texture(image_path)
        w = texture.width
        h = texture.height
        super().__init__(
            name, image_path, x, y, w, h, 1,
            arcade.XYWH(0, 0, w,h),
            isMouseInteract=False
        )

        self.player = player
        self.sound = sound
        self.interactionRange = interactionRange
        self.onInteract = onInteract

        self.isNearby = False

    def loadTexture(self):
        self.image = img_t.loadImage(self.image_path)
        self.texture = img_t.createTexture(self.image, self.name)
        self.scale = self.imageScale

    def update(self, dt):
        # Check distance from Sam
        distanceX = abs(self.center_x - self.player.x)
        distanceY = abs(self.center_y - self.player.y)

        self.isNearby = (
            distanceX < self.interactionRange
            and distanceY < self.interactionRange
        )

        # Darken when nearby
        if self.isNearby:
            self.color = (160, 160, 160)
        else:
            self.color = (255, 255, 255)

    def interact(self):
        if not self.isNearby:
            return

        if self.sound:
            Sound.play(self.sound)

        if self.onInteract:
            self.onInteract()

    def drawEffects(self):
        if not self.isNearby:
            return

        x = self.center_x
        y = self.center_y + self.height / 2 + 25

        arcade.draw_lbwh_rectangle_filled(
            x - 68, y - 18, 136, 36, COFFEE
        )

        arcade.draw_lbwh_rectangle_filled(
            x - 65, y - 15, 130, 30, CREAM
        )

        arcade.draw_text(
            "[ E ] to Interact",
            x, y, COFFEE, 11,
            font_name="Lower Pixel",
            anchor_x="center",
            anchor_y="center"
        )

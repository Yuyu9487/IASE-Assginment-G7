"""Invisible click region that inherits teammate's InteractableObject."""
import arcade
from Objects.InteractableObject import InteractableObject


class RestaurantItem(InteractableObject):
    def __init__(self, name, image_path, bounds, on_interact, layer=2):
        left, right, bottom, top = bounds

        center_x=450
        center_y=250

         # Convert world coordinates to local coordinates
        rect = arcade.LBWH(
            left - center_x,
            bottom - center_y,
            right - left,
            top - bottom
        )

        # Use teammate's parent class
        super().__init__(
            name,
            str(image_path),
            center_x,
            center_y,
            900,
            500,
            layer,
            rect,
            isMouseInteract=True,
            canDrag=False
        )

        # Synchronize hitbox position with sprite center
        self.hit_box.position = (
            self.center_x,
            self.center_y
        )

        self._on_interact = on_interact

    def interact(self):
        return self._on_interact()

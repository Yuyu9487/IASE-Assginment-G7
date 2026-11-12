"""Scene 4 money object. Uses the team's InteractableObject base class."""
import arcade
from Objects.InteractableObject import InteractableObject


class MoneyObject(InteractableObject):

    def __init__(self, amount, image_path, bounds, center_x=450, center_y=250, layer=10):

        left, right, bottom, top = bounds

        # Convert world coordinates to local coordinates
        local_left = left - center_x
        local_right = right - center_x
        local_bottom = bottom - center_y
        local_top = top - center_y

        # Pass local hitbox coordinates to parent class
        rect = arcade.LBWH(
            local_left,
            local_bottom,
            local_right - local_left,
            local_top - local_bottom
        )

        super().__init__(
            amount,
            str(image_path),
            center_x,
            center_y,
            900,
            500,
            layer,
            rect,
            isMouseInteract=True,
            canDrag=True
        )

        # Use the original scene coordinate bounds
        # Convert them to sprite-local hitbox points
        self.hit_box = arcade.hitbox.HitBox([
            (left - self.center_x, bottom - self.center_y),
            (right - self.center_x, bottom - self.center_y),
            (right - self.center_x, top - self.center_y),
            (left - self.center_x, top - self.center_y)
        ])

        # Ensure hitbox uses sprite's world position
        self.hit_box.position = (self.center_x, self.center_y)

        self.amount = amount
        self.start_x = center_x
        self.start_y = center_y



    def interact(self):
        return self.amount

    def on_drag(self, x, y, dx, dy):
        if self.canDrag:
            self.center_x += dx
            self.center_y += dy

    def reset_position(self):
        self.center_x = self.start_x
        self.center_y = self.start_y

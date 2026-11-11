
from UIComponents.Button import Button
import arcade

COFFEE = (104, 71, 53)
CREAM = (255, 241, 214)

class ChoiceMenu: #need to implement onSelect yourself :)
    def __init__(self, ui_manager, choices, x=950, y=350, onSelect=None):
        self.x = x
        self.y = y
        self.ui_manager = ui_manager
        self.choices = choices
        self.onSelect = onSelect

        self.visible = False
        self.buttons = []

        self.width = 190
        self.height = len(choices) * 55 + 25

        for i in range(len(choices)):
            button = Button(
                choices[i], #text
                self.x,
                self.y + i * 55-25, #button use xywh, so set the y
                150,
                50
            )

            @button.event("on_click")
            def clicked(event, choice=choices[i]):
                self.select(choice)

            self.buttons.append(button)

    def open(self):
        if self.visible:
            return

        self.visible = True

        for button in self.buttons:
            self.ui_manager.add(button)

    def close(self):
        if not self.visible:
            return

        self.visible = False

        for button in self.buttons:
            self.ui_manager.remove(button)

    def select(self, choice):
        self.close()

        if self.onSelect:
            self.onSelect(choice)

    def update(self, dt):
        if not self.visible:
            return

        for button in self.buttons:
            button.update(dt)

    def draw(self):
        if not self.visible:
            return

        arcade.draw_rect_filled(
            arcade.XYWH(
                self.x,
                self.y,
                self.width + 6,
                self.height + 6
            ),
            COFFEE
        )

        arcade.draw_rect_filled(
            arcade.XYWH(
                self.x,
                self.y,
                self.width,
                self.height
            ),
            CREAM
        )
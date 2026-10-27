import arcade
from UIComponents.Button import Button
COFFEE = (104, 71, 53)
CREAM = (255, 241, 214)

WINDOW_WIDTH = 1080
WINDOW_HEIGHT = 720

PANEL_WIDTH = 330
PANEL_HEIGHT = 350

class Pause: #only need sound, auto fill size
    def __init__(self, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, hover_sound=None):
        self.windowWidth = width
        self.windowHeight = height
        self.centerX = width / 2
        self.centerY = height / 2

        self.visible = False
        self.mouse_x = 0
        self.mouse_y = 0

        self.resume_button = Button("RESUME", self.centerX, self.centerY + 55, 240, 55, hover_sound=hover_sound)
        self.settings_button = Button("SETTINGS", self.centerX, self.centerY - 15, 240, 55, hover_sound=hover_sound)
        self.exit_button = Button("EXIT", self.centerX, self.centerY - 85, 240, 55, hover_sound=hover_sound)

        self.buttons = [self.resume_button, self.settings_button, self.exit_button]

    def draw(self):
        if not self.visible: #no need draw if not visible
            return
        
        arcade.draw_rect_filled( #darken the rest with transparent black
            arcade.XYWH(self.centerX, self.centerY, self.windowWidth, self.windowHeight),
            (0, 0, 0, 170)
        )

        arcade.draw_rect_filled( #panel
            arcade.XYWH(self.centerX, self.centerY, PANEL_WIDTH, PANEL_HEIGHT), 
            CREAM
        )

        arcade.draw_rect_outline( #outline
            arcade.XYWH(self.centerX, self.centerY, PANEL_WIDTH, PANEL_HEIGHT), 
            COFFEE, 
            border_width=5
        )

        arcade.draw_text(
            "PAUSED", 
            self.centerX, self.centerY + 120, 
            COFFEE,
            font_size=32, 
            bold=True, 
            anchor_x="center", 
            anchor_y="center"
        )

        for button in self.buttons:
            button.draw()

    def update(self, delta_time):
        if not self.visible:
            return

        for button in self.buttons:
            button.update_hover(self.mouse_x, self.mouse_y)
            button.update(delta_time)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.visible = not self.visible

    def on_mouse_motion(self, x, y):
        self.mouse_x = x
        self.mouse_y = y

    def on_mouse_press(self, x, y, game_view):
        if not self.visible:
            return
        #on mouse click, check if its in the buttons or not

        if self.resume_button.is_clicked(x, y):
            self.visible = False
        elif self.settings_button.is_clicked(x, y):
            return
            #to be implemented...
        elif self.exit_button.is_clicked(x, y):
            game_view.window.close()
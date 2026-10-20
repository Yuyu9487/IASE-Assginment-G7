import arcade
import MainMenu

WINDOW_W = 1080
WINDOW_H = 720
WINDOW_TITLE = "Gourmet Bar"

window = arcade.Window(WINDOW_W, WINDOW_H, WINDOW_TITLE)
window.show_view(MainMenu.MainMenu(arcade.csscolor.CORNFLOWER_BLUE))
arcade.run()
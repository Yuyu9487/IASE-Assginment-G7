import arcade
import arcade.gui
import BaseView

from UIComponents.Pause import Pause
from UIComponents.MoneyHUD import MoneyHUD
from Objects.Scene2.Layout import MENU_ON_TABLE
from Objects.Scene2.Common import draw_hint

from Objects.Scene2.MenuBook import MenuBook
from Objects.Ipad import Ipad
from Objects.ImageObject import ImageObject
from Objects.ObjectsManager import ObjectsManager
from Objects.Scene3.TreePot import TreePot

class Scene3(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        # camera
        self.camera.zoom = 1.0
        self.camera.position = (770, 100)
        self.ui_camera = arcade.Camera2D()
        self.ui_camera.projection = arcade.LRBT(0, self.WORLD_W, 0, self.WORLD_H)
        self.ui_camera.position = (0, 0)

        # phase represent the current task: 0 = ordering, 1 = minigame, 2 = eat dinner
        self.phase = 0
        self.time = 0.0

        # ordering phase variable
        self.fade_time = None
        self.max_fade_time = 0.7
        self.hand_cursor = False

        # variables
        self.orderList : list

        # Components
        self.pauseMenu = Pause(self.ui_manager)
        self.objManager = ObjectsManager()

        # Menu Ordering Objects
        self.money_hud = MoneyHUD(right=self.WORLD_W - 12, top=self.WORLD_H - 10, start=100)
        self.menu_book = MenuBook(x=1300, y=300, w=58, h=56, screen_w=self.WORLD_W, screen_h=self.WORLD_H,
                                    on_order=self.on_order, order_target=self.money_hud.target_pos, on_done=self.doneOrder)
        self.menu_book.table_pos = (int((1300 - self.camera.position[0]) * self.camera.zoom + self.WORLD_W / 2),
                                    int((300 - self.camera.position[1]) * self.camera.zoom + self.WORLD_H / 2))

        # Minigame Objects
        self.ipad = Ipad(MENU_ON_TABLE[0], 300, on_finished=lambda: self.finish_minigame())
        self.ipad.place(self.ipad.rest_pos[0], -80, self.ipad.rest_scale, 0)
        self.ipad.alpha = 0
        self.ipad_behind_table = True

        # outside Objects
        self.objManager.addObject(ImageObject(name="outside", image_path=r"Assets/Scene3_Object/Scene3_outside.png", center_x=1920/2,
                                              center_y=1080/2, w = 1920, h = 1080, layer = 0))
        self.objManager.addObject(ImageObject(name="wall", image_path=r"Assets/Scene3_Object/Scene3.png", center_x=1920/2,
                                              center_y=1080/2, w = 1920, h = 1080, layer = 3))

        # inside Objects
        self.objManager.addObject(self.menu_book)
        self.objManager.addObject(TreePot(100, 200))
        self.objManager.addObject(TreePot(300, 200))

        # scene start
        self.menu_book.deliver()

    # mouse position on window -> ui camera position
    def mouse_to_ui(self, x, y):
        self.ui_camera.viewport = self.camera.viewport
        wx, wy, wz = self.ui_camera.unproject((x, y))
        return wx, wy

    def nextPhase(self):
        self.phase += 1
        if self.phase == 0:
            self.menu_book.deliver()
        elif self.phase == 1:
            self.phase = 2
        elif self.phase == 2:
            return
        else:
            self.phase = 0

    # Ordering methods
    def setOrderFee(self):
        for name, count, price in self.orderList:
            self.ORDER_FEE += price * count
        print("Order Fee: ", self.ORDER_FEE)

    def doneOrder(self):
        if self.fade_time is None:
            self.fade_time = 0.0
            self.window.set_mouse_cursor(None)
            self.orderList = self.menu_book.ordered_items()
            self.setOrderFee()

    def on_order(self, name, price):
        self.money_hud.spend(price, name)

    # Minigame Methods
    def finish_minigame(self):
        self.nextPhase()

    def on_update(self, dt):
        self.time += dt
        if self.phase == 0:
            self.money_hud.update(dt)
            if self.fade_time is not None:
                self.fade_time += dt
                if self.fade_time >= self.max_fade_time:
                    self.fade_time = None
                    self.phase += 1
        self.objManager.update(dt)

    def on_draw(self):
        super().on_draw()
        self.objManager.draw()
        if self.phase == 0:
            self.ui_camera.viewport = self.camera.viewport
            self.ui_camera.use()
            self.menu_book.draw_overlay()
            self.money_hud.draw()
    
            # black fade: from black at the start, to black after Done (0 = clear, 1 = black)
            fade = max(1 - self.time / self.max_fade_time, 0 if self.fade_time is None else min(1.0, self.fade_time / self.max_fade_time))
            if fade > 0:
                arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, int(255 * fade)))

        self.camera.use()
        self.ui_manager.draw()

    def on_mouse_motion(self, x, y, dx, dy):
        if self.phase == 0:
            wx, wy = self.mouse_to_ui(x, y)
            self.menu_book.on_mouse_motion(wx, wy)
            over = self.menu_book.dish_at(wx, wy) is not None
            if over != self.hand_cursor:
                self.hand_cursor = over
                cursor = self.window.get_system_mouse_cursor(self.window.CURSOR_HAND) if over else None
                self.window.set_mouse_cursor(cursor)

    def on_mouse_press(self, x, y, button, modifiers):
        if self.phase == 0 and button == arcade.MOUSE_BUTTON_LEFT and self.fade_time is None:
            self.menu_book.on_mouse_press(*self.mouse_to_ui(x, y))

    def on_mouse_release(self, x, y, button, modifiers):
        if self.phase == 0 and button == arcade.MOUSE_BUTTON_LEFT:
            self.menu_book.on_mouse_release(*self.mouse_to_ui(x, y))

    def on_key_press(self, key, modifiers):
        if self.phase == 0:
            if self.fade_time is None and key == arcade.key.M:  # ignore input while fading out
                self.menu_book.deliver()    # later: the waiter brings it
                self.menu_book.open()
            self.menu_book.on_key_press(key)
        return
    
    def on_key_release(self, key, modifiers):
        return

if __name__ == "__main__":
    window = arcade.Window(1080, 720, "Scene 1b")
    window.show_view(Scene3(arcade.csscolor.CORNFLOWER_BLUE))
    arcade.run()
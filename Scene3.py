import arcade
import arcade.gui
import BaseView

from Scene4 import Scene4

from UIComponents.Pause import Pause
from UIComponents.MoneyHUD import MoneyHUD
from UIComponents.ChoiceMenu import ChoiceMenu
from UIComponents.CharacterDialog import DialogBox
from Objects.Scene2.Common import ease_in_out, lerp

from Objects.ObjectsManager import ObjectsManager
from Objects.Scene2.MenuBook import MenuBook
from Objects.Ipad import Ipad
from Objects.ImageObject import ImageObject
from Objects.InteractableObject import InteractableObject
from Objects.Scene3.TreePot import TreePot
from Objects.Scene3.DinnerManager import DinnerManager

from Particles.CloudSpawner import CloudSpawner
from Particles.OutPeopleSpawner import OutPeopleSpawner

from SoundManager import SoundManager
from Objects.Sound import Sound

CHARACTER_FRAMES = []          # e.g. ["Assets/characters/protagonist/take_ipad_0.png", ...]
CHARACTER_POS = (285, 170)     # centre of the frames in the world (next to the chair)
CHARACTER_SIZE = (120, 180)    # w, h in world units
CHARACTER_FPS = 8

TIMES = {"enter": 0.6, "slide": 1.0, "drop": 0.45, "rest": 0.5}
# which phase comes after each timed phase ("enter" goes to "character" first if there are frames)
NEXT = {"enter": "slide", "slide": "drop", "drop": "rest", "rest": "ipad"}

# overshoot a little then settle (the bounce when the iPad lands)
def ease_out_back(t, s=1.7):
    t -= 1
    return 1 + (s + 1) * t ** 3 + s * t ** 2

class Scene3(BaseView.BaseView):
    def __init__(self, backgroundColor):
        super().__init__(backgroundColor)

        # camera
        self.camera.zoom = 1.0
        self.camera.position = ((1280 - self.WORLD_W)/2, (720 - self.WORLD_H)/2 + 50)

        self.ui_camera = arcade.Camera2D()
        self.ui_camera.projection = arcade.LRBT(0, self.WORLD_W, 0, self.WORLD_H)
        self.ui_camera.position = (0, 0)

        # UI
        self.choiceMenu = ChoiceMenu(self.ui_manager, ["Order", "Payment"], onSelect=self.endingChoose)
        self.dialogueBox = DialogBox()

        # phase represent the current task: 0 = ordering, 1 = minigame, 2 = eat dinner, 3 = decide
        self.phase = 0
        self.time = 0.0

        # ordering phase variable
        self.fade_time = None
        self.max_fade_time = 0.7
        self.hand_cursor = False

        # minigame character frames
        self.char_textures = [arcade.load_texture(p) for p in CHARACTER_FRAMES]
        self.character : arcade.Sprite = arcade.Sprite(self.char_textures[0]) if self.char_textures else None
        self.char_list = arcade.SpriteList()
        if self.character:
            self.character.center_x, self.character.center_y = CHARACTER_POS
            self.character.width, self.character.height = CHARACTER_SIZE
            self.char_list.append(self.character)

        # minigame phase variable
        self.ipad = Ipad(self.WORLD_W/2, self.WORLD_H/2, on_finished=lambda: self.finish_minigame())
        self.ipad.place(self.ipad.rest_pos[0], -80, self.ipad.rest_scale, 0)
        self.ipad.alpha = 0
        self.minigamePhase = "enter"
        self.t = 0.0
        self.ipad_behind_table = True
        self.done_text = arcade.Text("Bon appetit!  (next scene goes here)", self.WORLD_W / 2, 440, 
                                     arcade.color.WHITE, 16, anchor_x="center", anchor_y="center", bold=True)

        # variables
        self.orderList : list

        # Components
        self.pauseMenu = Pause(self.ui_manager)
        self.objManager = ObjectsManager()

        # Menu Ordering Objects
        self.money_hud = MoneyHUD(right=self.WORLD_W - 12, top=self.WORLD_H - 10, start=self.MONEY)
        self.menu_book = MenuBook(x=1280/2, y=300, w=120, h=90, screen_w=self.WORLD_W, screen_h=self.WORLD_H,
                                    on_order=self.on_order, order_target=self.money_hud.target_pos, on_done=self.doneOrder)
        self.menu_book.table_pos = (int((1280/2 - self.camera.position[0]) * self.camera.zoom + self.WORLD_W / 2),
                                    int((300 - self.camera.position[1]) * self.camera.zoom + self.WORLD_H / 2))

        # Dinner Manage
        self.dinnerManager = DinnerManager(self.objManager, 1280/2, 300, self.WORLD_W, self.WORLD_H, self.doneDinner, self.dialogueBox)

        # outside Objects
        self.objManager.addObject(ImageObject(name="outside", image_path=r"Assets/Scene3_Object/Scene3_outside.png", center_x=1280/2,
                                              center_y=720/2, w = 1280, h = 720, layer = 0))
        self.objManager.addObject(CloudSpawner(1280, 660))
        self.objManager.addObject(OutPeopleSpawner(1280/2, 420, 1280))
        self.objManager.addObject(ImageObject(name="wall", image_path=r"Assets/Scene3_Object/Scene3.png", center_x=1280/2,
                                              center_y=720/2, w = 1280, h = 720, layer = 3))
        # self.objManager.addObject(InteractableObject("test object", r"Assets/foods/Spaghetti_Bolognese_1.png", 1280/2, 720/2, 100, 100, 20, arcade.XYWH(0, 0, 100, 100), True, True))

        # inside Objects
        self.objManager.addObject(TreePot(360, 420))
        self.objManager.addObject(TreePot(960, 420))

        # scene start
        self.menu_book.deliver()

    # mouse position on window -> ui camera position
    def mouse_to_ui(self, x, y):
        self.ui_camera.viewport = self.camera.viewport
        wx, wy, wz = self.ui_camera.unproject((x, y))
        return wx, wy

    def nextPhase(self):
        self.phase += 1

        if self.phase == 1:
            self.startMinigame()
        elif self.phase == 2:
            self.dinnerManager.startDinner(self.orderList)
        elif self.phase == 3:
            self.choiceMenu.open()
        else:
            self.phase = 0
            self.menu_book.reset()
            self.menu_book.deliver()

    # Ordering methods
    # def setOrderFee(self):
    #     for name, count, price in self.orderList:
    #         self.ORDER_FEE += price * count
    #     print("Order Fee: ", self.ORDER_FEE)

    def doneOrder(self):
        if self.fade_time is None:
            self.fade_time = 0.0
            self.window.set_mouse_cursor(None)
            self.orderList = self.menu_book.ordered_items()

    def on_order(self, name, price):
        self.money_hud.spend(price, name)
        BaseView.BaseView.ORDER_FEE += price

    # Minigame Methods
    def finish_minigame(self):
        self.nextPhase()

    def endingChoose(self, choice):
        if choice == "Order":
            print(" -- continue order")
            self.nextPhase()
        elif choice == "Payment":
            print(" -- going to payment scene")
            self.window.show_view(Scene4(self.backgroundColor))
        self.choiceMenu.close()

    # Dinner Methods
    def doneDinner(self):
        self.nextPhase()

    def startMinigame(self):
        self.ipad = Ipad(self.WORLD_W/2, self.WORLD_H/2, orders=self.orderList, on_finished=lambda: self.finish_minigame())
        self.ipad.place(self.ipad.rest_pos[0], -80, self.ipad.rest_scale, 0)
        self.ipad.alpha = 0
        self.minigamePhase = "enter"
        self.t = 0.0
        self.ipad_behind_table = True

    def minigame_next(self, phase):
        self.minigamePhase, self.t = phase, 0.0
        if phase == "ipad":
            self.ipad.open()
        elif phase == "done":
            self.nextPhase()

    def minigame_update(self, dt):
        self.t += dt
        self.ipad.update(dt)
        p, t = self.minigamePhase, self.t
        rx, ry = self.ipad.rest_pos
        s = self.ipad.rest_scale
        k = min(1.0, t / TIMES[p]) if p in TIMES else 0.0    # progress of a timed minigamePhase: 0 -> 1
        e = ease_in_out(k)                                    # same, but smooth start + stop

        if p == "character":
            i = int(t * CHARACTER_FPS)
            if i >= len(self.char_textures):
                self.minigame_next("slide")
            else:
                self.character.texture = self.char_textures[i]
                self.character.width, self.character.height = CHARACTER_SIZE

        elif p == "slide":     # rise from under the table, fading in, up past the tabletop
            self.ipad.place(rx - 30 + 30 * e, lerp(40, ry + 70, e), s, lerp(-10, 4, e))
            self.ipad.alpha = int(255 * min(1.0, 2 * k))     # fully visible halfway through
            self.ipad_behind_table = e < 0.75                 # comes out in front once it's above the top

        elif p == "drop":      # put it down on the table with a little bounce
            self.ipad.place(rx, lerp(ry + 70, ry, ease_out_back(k, 2.2)), s, lerp(4, 0, k))

        # every timed phase: when its time is up, go to the phase after it
        if p in NEXT and t >= TIMES[p]:
            self.minigame_next("character" if p == "enter" and self.character else NEXT[p])

    def minigame_draw(self):
        behind = self.ipad_behind_table and self.minigamePhase in ("enter", "character", "slide")
        self.char_list.draw()
        if not behind:                 # on / above the table, or zoomed in
            self.ipad.draw()

        if self.ipad.dim < 0.5:        # money hidden while the iPad fills the screen
            self.money_hud.draw()
        if self.minigamePhase == "done":
            self.done_text.draw()
        if self.minigamePhase == "enter":      # fade in from black
            a = int(255 * (1 - min(1.0, self.t / TIMES["enter"])))
            arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, a))
        self.ui_manager.draw()

    # background music when the scene opens
    def on_show_view(self):
        super().on_show_view()
        Sound.play_bgm(SoundManager.home)

    def on_update(self, dt):
        self.fpsTime += dt
        if self.fpsTime < 1/self.FPS:
            return
        else:
            dt = self.fpsTime
            self.fpsTime = 0.0
        self.time += dt
        if self.phase == 0:
            self.menu_book.update(dt)
            self.money_hud.update(dt)
            if self.fade_time is not None:
                self.fade_time += dt
                if self.fade_time >= self.max_fade_time:
                    self.fade_time = None
                    self.nextPhase()
        elif self.phase == 1:
            self.minigame_update(dt)
        elif self.phase == 2:
            self.dialogueBox.update(dt)
            self.dinnerManager.update(dt)
        else:
            self.choiceMenu.update(dt)
        self.objManager.update(dt)

    def on_draw(self):
        super().on_draw()
        self.objManager.draw()
        if self.phase == 0:
            arcade.draw_sprite(self.menu_book)
            self.ui_camera.viewport = self.camera.viewport
            self.ui_camera.use()
            self.menu_book.draw_overlay()
            self.money_hud.draw()
    
            # black fade: from black at the start, to black after Done (0 = clear, 1 = black)
            fade = max(1 - self.time / self.max_fade_time, 0 if self.fade_time is None else min(1.0, self.fade_time / self.max_fade_time))
            if fade > 0:
                arcade.draw_lrbt_rectangle_filled(0, self.WORLD_W, 0, self.WORLD_H, (0, 0, 0, int(255 * fade)))
        elif self.phase == 1:
            self.ui_camera.viewport = self.camera.viewport
            self.ui_camera.use()
            self.minigame_draw()
        elif self.phase == 2:
            self.ui_camera.viewport = self.camera.viewport
            self.ui_camera.use()
            self.dialogueBox.draw()
        else:
            pass

        self.window.default_camera.use()
        self.choiceMenu.draw()
        self.pauseMenu.draw()
        self.ui_manager.draw()

    def on_mouse_motion(self, x, y, dx, dy):
        if self.phase == 0:
            ux, uy = self.mouse_to_ui(x, y)
            self.menu_book.on_mouse_motion(ux, uy)
            over = self.menu_book.dish_at(ux, uy) is not None
            if over != self.hand_cursor:
                self.hand_cursor = over
                cursor = self.window.get_system_mouse_cursor(self.window.CURSOR_HAND) if over else None
                self.window.set_mouse_cursor(cursor)
        elif self.phase == 1:
            self.ipad.on_mouse_motion(*self.mouse_to_ui(x, y))
        elif self.phase == 2:
            pass
        else:
            pass

    def on_mouse_press(self, x, y, button, modifiers):
        if self.phase == 0 and button == arcade.MOUSE_BUTTON_LEFT and self.fade_time is None:
            self.menu_book.on_mouse_press(*self.mouse_to_ui(x, y))
        elif self.phase == 1 and button == arcade.MOUSE_BUTTON_LEFT:
            self.ipad.on_mouse_press(*self.mouse_to_ui(x, y))
        elif self.phase == 2:
            wx, wy = self.mouse_to_world(x, y)
            self.objManager.mouse_press(wx, wy, button, modifiers)
        else:
            pass

    def on_mouse_release(self, x, y, button, modifiers):
        if self.phase == 0 and button == arcade.MOUSE_BUTTON_LEFT:
            self.menu_book.on_mouse_release(*self.mouse_to_ui(x, y))
        elif self.phase == 1:
            pass
        elif self.phase == 2:
            wx, wy = self.mouse_to_world(x, y)
            self.objManager.mouse_release(wx, wy, button, modifiers)
        else:
            pass

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        wx, wy = self.mouse_to_world(x, y)
        self.objManager.mouse_drag(wx, wy, dx, dy, buttons, modifiers)

    def on_key_press(self, key, modifiers):
        if self.phase == 0:
            if self.fade_time is None and key == arcade.key.M:  # ignore input while fading out
                self.menu_book.deliver()    # later: the waiter brings it
                self.menu_book.open()
            self.menu_book.on_key_press(key)
        elif self.phase == 1:
            self.ipad.on_key_press(key)
        elif self.phase == 2:
            self.dialogueBox.on_key_press(key, modifiers)
        else:
            self.pauseMenu.on_key_press(key, modifiers)
    
    def on_key_release(self, key, modifiers):
        if self.phase == 0:
            pass
        elif self.phase == 1:
            self.ipad.on_key_release(key)
        elif self.phase == 2:
            pass
        else:
            pass

if __name__ == "__main__":
    Sound.bgmVolume = 0.0
    window = arcade.Window(1080, 720, "Scene 3")
    window.show_view(Scene3(arcade.csscolor.BLACK))
    arcade.run()
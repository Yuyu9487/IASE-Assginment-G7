import arcade
from Objects.InteractableObject import InteractableObject
from Objects.Object import Object

class ObjectsManager():
    def __init__(self):
        self.static_objects = arcade.SpriteList()
        self.interactable_objects = arcade.SpriteList()
        self.dragedObject : InteractableObject = None

    def addObject(self, new_object):
        if isinstance(new_object, InteractableObject):
            inserted = False
            for i in range(0, len(self.interactable_objects)):
                if new_object.layer < self.interactable_objects[i].layer:
                    self.interactable_objects.insert(i, new_object)
                    inserted = True
                    break
            if not inserted:
                self.interactable_objects.append(new_object)
        else:
            inserted = False
            for i in range(0, len(self.static_objects)):
                if new_object.layer < self.static_objects[i].layer:
                    self.static_objects.insert(i, new_object)
                    inserted = True
                    break
            if not inserted:
                self.static_objects.append(new_object)

    def update(self, delta):
        for i in range(0, len(self.interactable_objects)):
            self.interactable_objects[i].update(delta)
        for i in range(0, len(self.static_objects)):
            self.static_objects[i].update(delta)

    def mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            for i in range(0, len(self.interactable_objects)):
                if self.interactable_objects[i].isMouseInteract and self.interactable_objects[i].check_collide_with_point(x, y):
                    if self.interactable_objects[i].canDrag:
                        self.dragedObject = self.interactable_objects[i]
                        return
                    else:
                        self.interactable_objects[i].interact()

    def mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        if self.dragedObject != None:
            self.dragedObject.on_drag(x, y, dx, dy)

    def mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.dragedObject = None

    def key_input(self, x, y, key, modifiers):
        for i in range(0, len(self.interactable_objects)):
            if not self.interactable_objects[i].isMouseInteract and self.interactable_objects[i].check_collide_with_point(x, y):
                self.interactable_objects[i].interact()
        return

    def draw(self):
        for obj in self.static_objects:
            arcade.draw_sprite(obj)
            obj.draw()
        for obj in self.interactable_objects:
            arcade.draw_sprite(obj)
            obj.draw()
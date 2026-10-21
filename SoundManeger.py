import arcade
from pathlib import Path

class SoundManager:
    def __init__(self):
        #store all sounds effect
        sound_folder = Path(r"C:\Users\USER\Documents\GitHub\IASE-Assginment-G7\Assets\sound_folder")

        #load audio files
        self.dog = arcade.load_sound(str(sound_folder / "dog.mp3"))

    def play_dog(self):
        arcade.play_sound(self.dog)
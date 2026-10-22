import arcade
from pathlib import Path

class SoundManager:
    #store all sounds effect
    sound_folder = Path(r"Assets\sound_folder")

    #load audio files
    dog = arcade.load_sound(str(sound_folder / "dog.mp3"))

    @staticmethod
    def play_dog():
        arcade.play_sound(SoundManager.dog)
    @staticmethod
    def stop_dog():
        arcade.stop_sound(SoundManager.dog)
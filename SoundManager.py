import arcade
from pathlib import Path

class SoundManager:
    #store all sounds effect
    sound_folder = Path(r"Assets\sound_folder")

    #load audio files
    dog = arcade.load_sound(str(sound_folder / "dog.mp3"))

    sam = arcade.load_sound(str(sound_folder / "sam.wav"))
    narrator = arcade.load_sound(str(sound_folder / "narrator.wav"))
    police = arcade.load_sound(str(sound_folder / "police.wav"))
    waiter = arcade.load_sound(str(sound_folder / "waiter.wav"))
    cashier = arcade.load_sound(str(sound_folder / "cashier.wav"))
    loveInterest = arcade.load_sound(str(sound_folder / "loveInterest.wav"))

    @staticmethod
    def play_dog():
        arcade.play_sound(SoundManager.dog)

    def play_something(sound):
        arcade.play_sound(sound)

    @staticmethod
    def stop_dog():
        arcade.stop_sound(SoundManager.dog)
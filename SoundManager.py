import arcade
from pathlib import Path
from Objects.Sound import Sound

class SoundManager:
    #store all sounds effect
    sound_folder = Path(r"Assets\sound_folder")

    #bgm
    title = Sound(arcade.load_sound(str(sound_folder / "title.wav")), 0.4)
    home = Sound(arcade.load_sound(str(sound_folder / "home.wav")), 0.4)
    town = Sound(arcade.load_sound(str(sound_folder / "town.wav")), 0.2)
    tv = Sound(arcade.load_sound(str(sound_folder / "tv.wav")), 0.4)

    #voices
    sam = Sound(arcade.load_sound(str(sound_folder / "sam.wav")), 1.0)
    reporter = Sound(arcade.load_sound(str(sound_folder / "reporter.wav")), 1.0)
    narrator = Sound(arcade.load_sound(str(sound_folder / "narrator.wav")),1.0)
    police = Sound(arcade.load_sound(str(sound_folder / "police.wav")), 1.0)
    waiter = Sound(arcade.load_sound(str(sound_folder / "waiter.wav")),1.0)
    cashier = Sound(arcade.load_sound(str(sound_folder / "cashier.wav")), 1.0)
    loveInterest = Sound(arcade.load_sound(str(sound_folder / "loveInterest.wav")), 1.0)
    king = Sound(arcade.load_sound(str(sound_folder / "king.wav")), 1.0)

    #scene1b
    walk = Sound(arcade.load_sound(str(sound_folder / "walk.wav")), 1.0)
    kick = Sound(arcade.load_sound(str(sound_folder / "kick.mp3")), 1.0)
    kick2 = Sound(arcade.load_sound(str(sound_folder / "kick2.mp3")), 2)
    coin = Sound(arcade.load_sound(str(sound_folder / "coin.mp3")), 1.0)
    found = Sound(arcade.load_sound(str(sound_folder / "found.mp3")), 0.3)
    yippe = Sound(arcade.load_sound(str(sound_folder / "yippee.mp3")), 1.0)
    explode = Sound(arcade.load_sound(str(sound_folder / "explode.mp3")), 1.0)
    shaking = Sound(arcade.load_sound(str(sound_folder / "shaking.mp3")), 1.0)
    sad = Sound(arcade.load_sound(str(sound_folder / "sad.mp3")), 0.25)

    # scene 3
    eating = Sound(arcade.load_sound(str(sound_folder / "Eating.mp3")), 0.7)
    drinking = Sound(arcade.load_sound(str(sound_folder / "Drinking.mp3")), 0.7)

    # scene 4
    donation = Sound(arcade.load_sound(str(sound_folder / "donation.mp3")), 1.0)
    click = Sound(arcade.load_sound(str(sound_folder / "click_sound.mp3")), 1.0)
    desktop = Sound(arcade.load_sound(str(sound_folder / "keyboard_typing.mp3")), 1.0)
    pos = Sound(arcade.load_sound(str(sound_folder / "pos.mp3")), 1.0)
    flower = Sound(arcade.load_sound(str(sound_folder / "flower_break.mp3")), 1.0)
    police_siren = Sound(arcade.load_sound(str(sound_folder / "police siren.mp3")), 1.0)
    no = Sound(arcade.load_sound(str(sound_folder / "no.mp3")), 1.0)
    money_click = Sound(arcade.load_sound(str(sound_folder / "money_click.mp3")), 1.0)
    moving = Sound(arcade.load_sound(str(sound_folder / "moving.mp3")), 1.0)
    kitten = Sound(arcade.load_sound(str(sound_folder / "kitten.mp3")), 1.0)
    bungalow = Sound(arcade.load_sound(str(sound_folder / "bungalow.mp3")), 1.0)
    bomb = Sound(arcade.load_sound(str(sound_folder / "bomb.mp3")), 1.0)

    # SoundManager.dog.play()

    def play_something(sound):
        arcade.play_sound(sound)


    @staticmethod
    def stop_dog():
        arcade.stop_sound(SoundManager.dog)
        SoundManager.dog.play()

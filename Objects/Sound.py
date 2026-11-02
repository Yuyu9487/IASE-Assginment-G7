import arcade

class Sound():
    globalVolume = 1.0

    def __init__(self, sound : arcade.Sound, baseVolume : float):
        self.sound = sound
        self.baseVolume = baseVolume

    def play(self, globalVolume : float = globalVolume):
        v = self.baseVolume * globalVolume
        while v > 1:
            v -= 1
            arcade.play_sound(self.sound, volume=1.0)
        arcade.play_sound(self.sound, volume=v)

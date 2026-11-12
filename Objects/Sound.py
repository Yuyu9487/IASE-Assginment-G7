import arcade

class Sound():
    globalVolume = 1.0
    paused=False

    # store currenct playing sound
    activePlayers=[]

    def __init__(self, sound : arcade.Sound, baseVolume : float):
        self.sound = sound
        self.baseVolume = baseVolume

    def play(self, globalVolume=None):
        # don start sound when game is paused
        if Sound.paused:
            return None
        
        # Use current global volume if no value is provided
        if globalVolume is None:
            globalVolume = Sound.globalVolume

        # Calculate final sound volume
        final_volume = self.baseVolume * globalVolume

        # Limit volume between 0.0 and 1.0
        final_volume = max(0.0, min(1.0, final_volume))

        # remove players that already finished
        Sound.clean_finished_players()

        # play and store the player
        player=arcade.play_sound(self.sound, volume=final_volume)

        if player is not None:
            Sound.activePlayers.append((player, self.baseVolume))

        return player

    @staticmethod
    def clean_finished_players():
        remaining = []

        for player, base_volume in Sound.activePlayers:

            try:
                # Keep active playback and paused players
                if player.playing or Sound.paused:
                    remaining.append((player, base_volume))
            except (AttributeError, RuntimeError):
                pass

        Sound.activePlayers = remaining


    @staticmethod
    def pause_all():

        if Sound.paused:
            return

        # Remove finished sound players
        Sound.clean_finished_players()

        Sound.paused = True

        # Unpack player and base_volume
        for player, base_volume in Sound.activePlayers:

            if player is not None:
                player.pause()


    @staticmethod
    def resume_all():

        if not Sound.paused:
            return

        # Resume previously paused sound players
        for player, base_volume in Sound.activePlayers:

            if player is not None:
                player.play()

        Sound.paused = False

        Sound.clean_finished_players()


    @staticmethod
    def set_global_volume(volume):

        Sound.globalVolume = max(0.0, min(1.0, volume))

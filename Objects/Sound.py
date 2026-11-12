
import arcade

class Sound():
    globalVolume = 1.0
    bgmVolume = 1.0
    paused = False

    # Background music
    bgmPlayer = None
    bgmSound = None
    bgmBaseVolume = 0.2

    # store currenct playing sound
    activePlayers = []

    def __init__(self, sound: arcade.Sound, baseVolume: float):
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
        player = arcade.play_sound(self.sound, volume=final_volume)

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

        # Pause background music
        if Sound.bgmPlayer is not None:
            Sound.bgmPlayer.pause()

    @staticmethod
    def resume_all():
        if not Sound.paused:
            return

        # Resume previously paused sound players
        for player, base_volume in Sound.activePlayers:
            if player is not None:
                player.play()

        # Resume background music
        if Sound.bgmPlayer is not None:
            Sound.bgmPlayer.play()

        Sound.paused = False
        Sound.clean_finished_players()

    @staticmethod
    def set_global_volume(volume):
        # Limit global volume between 0.0 and 1.0
        Sound.globalVolume = max(0.0, min(1.0, volume))

        # Update active sound effects
        Sound.clean_finished_players()

        for player, base_volume in Sound.activePlayers:
            player.volume = base_volume * Sound.globalVolume

        # Update background music
        if Sound.bgmPlayer is not None:
            Sound.bgmPlayer.volume = (
                Sound.bgmBaseVolume *
                Sound.globalVolume *
                Sound.bgmVolume
            )

    @staticmethod
    def set_bgm_volume(volume):
        # Limit BGM volume between 0.0 and 1.0
        Sound.bgmVolume = max(0.0, min(1.0, volume))

        # Update currently playing background music
        if Sound.bgmPlayer is not None:
            Sound.bgmPlayer.volume = (
                Sound.bgmBaseVolume *
                Sound.globalVolume *
                Sound.bgmVolume
            )

    @staticmethod
    def play_bgm(sound, baseVolume=None):
        # don start sound when game is paused
        if Sound.paused:
            return

        # Don't restart the same background music
        if Sound.bgmSound is sound and Sound.bgmPlayer is not None:
            return

        # Stop previous background music
        Sound.stop_bgm()

        # Get actual arcade.Sound and base volume
        if isinstance(sound, Sound):
            if baseVolume is None:
                baseVolume = sound.baseVolume

            arcadeSound = sound.sound
        else:
            if baseVolume is None:
                baseVolume = 0.2

            arcadeSound = sound

        # Calculate final BGM volume
        volume = (
            baseVolume *
            Sound.globalVolume *
            Sound.bgmVolume
        )

        # Limit volume between 0.0 and 1.0
        volume = max(0.0, min(1.0, volume))

        # Play background music on loop
        player = arcade.play_sound(
            arcadeSound,
            volume=volume,
            loop=True
        )

        Sound.bgmSound = sound
        Sound.bgmPlayer = player
        Sound.bgmBaseVolume = baseVolume

    @staticmethod
    def stop_bgm():
        # Stop current background music
        if Sound.bgmPlayer is not None:
            arcade.stop_sound(Sound.bgmPlayer)

        Sound.bgmPlayer = None
        Sound.bgmSound = None

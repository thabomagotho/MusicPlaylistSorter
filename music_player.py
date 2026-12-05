import pygame
import os


class MusicPlayer:
    """Handle MP3 audio playback."""

    def play_song(self, song):
        """Play a song until the user presses Enter."""


        if not song.file_path:
            print("No audio file associated with this song.")
            return

        if not os.path.isfile(song.file_path):
            print("Audio file not found.")
            return

        try:
            pygame.mixer.init()
            pygame.mixer.music.load(song.file_path)
            pygame.mixer.music.play()

            print(f"\nNow playing: {song.name} - {song.singer}")

            input("Press Enter to stop playing...")

        except pygame.error as error:
            print(f"Unable to play song: {error}")

        finally:
            pygame.mixer.quit()
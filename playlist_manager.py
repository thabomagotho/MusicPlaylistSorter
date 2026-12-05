import os
import random
from music import Song, Playlist


class PlaylistManager:
    """Manage the playlists in the application."""

    def __init__(self):
        self.playlists = []

    def create_playlist(self, name):
        """Create and store a new playlist."""
        playlist = Playlist(name)
        self.playlists.append(playlist)
        return playlist

    def find_playlist(self, name):
        """Find a playlist by its name."""
        for playlist in self.playlists:
            if playlist.name.lower() == name.lower():
                return playlist

        return None

    def add_song(self, playlist_name, song):
        """Add a song to a playlist by name."""
        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            print("Playlist not found.")
            return

        playlist.add_song(song)

    def display_playlists(self):
        """Display every playlist and its songs."""
        if not self.playlists:
            print("There are no playlists yet.")
            return

        for playlist in self.playlists:
            playlist.display_songs()

    def rename_playlist(self, old_name, new_name):
        playlist = self.find_playlist(old_name)

        if playlist is None:
            print("Playlist not found.")
            return

        playlist.name = new_name

    def find_song(self, playlist_name, song_name):
        """Find a specific song in a playlist."""

        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            return None

        for song in playlist.songs:
            if song.name.lower() == song_name.lower():
                return song

        return None

    def delete_playlist(self, name):
        playlist = self.find_playlist(name)

        if playlist is None:
            print("Playlist not found.")
            return

        self.playlists.remove(playlist)

    def remove_song(self, playlist_name, song_name):
        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            print("Playlist not found.")
            return

        for song in playlist.songs:
            if song.name.lower() == song_name.lower():
                playlist.songs.remove(song)
                return

        print("Song not found.")

    def edit_song(self, playlist_name, old_song_name, new_name, new_singer, new_genre):
        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            print("Playlist not found.")
            return

        for song in playlist.songs:
            if song.name.lower() == old_song_name.lower():
                song.name = new_name
                song.singer = new_singer
                song.genre = new_genre
                return

        print("Song not found.")

    def sort_playlists(self):
        self.playlists.sort(key=lambda playlist: playlist.name.lower())

    def sort_songs(self, playlist_name):
        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            print("Playlist not found.")
            return

        playlist.songs.sort(key=lambda song: song.name.lower())

    def find_duplicates(self):
        """Identify duplicate songs and their playlists."""
        song_locations = {}

        for playlist in self.playlists:
            for song in playlist.songs:
                key = (song.name.lower(), song.singer.lower())

                if key not in song_locations:
                    song_locations[key] = []

                song_locations[key].append(playlist.name)

        duplicates = {}

        for song, playlists in song_locations.items():
            if len(playlists) > 1:
                duplicates[song] = playlists

        return duplicates

    def display_duplicates(self):
        """Display duplicate songs and their locations."""
        duplicates = self.find_duplicates()

        if not duplicates:
            print("No duplicate songs found.")
            return

        for song, playlists in duplicates.items():
            print(f"Song: {song[0]} - {song[1]}")
            print(f"Playlists: {', '.join(playlists)}")

    def shuffle_songs(self, playlist_name):
        """Randomly rearrange songs in a playlist."""
        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            print("Playlist not found.")
            return

        random.shuffle(playlist.songs)

    def import_playlist(self, filename, playlist_name):
        """Import a playlist containing MP3 songs."""

        try:
            with open(filename, "r", encoding="utf-8") as file:
                playlist = self.create_playlist(playlist_name)

                for line in file:
                    details = line.strip().split(",")

                    if len(details) != 4:
                        print("Invalid song entry. Skipping.")
                        continue

                    name, singer, genre, file_path = details

                    if not os.path.isfile(file_path) or not file_path.lower().endswith(".mp3"):
                        print(f"Invalid MP3 file for {name}. Skipping.")
                        continue

                    song = Song(name, singer, genre, file_path)
                    playlist.add_song(song)

            print(f"Imported {len(playlist.songs)} songs.")

        except FileNotFoundError:
            print("Playlist file not found.")

    def export_playlist(self, playlist_name, filename):
        """Export a playlist to a text file."""
        playlist = self.find_playlist(playlist_name)

        if playlist is None:
            print("Playlist not found.")
            return

        try:
            with open(filename, "w", encoding="utf-8") as file:
                for song in playlist.songs:
                    file.write(
                        f"{song.name},{song.singer},"
                        f"{song.genre},{song.file_path}\n"
                    )

            print("Playlist exported successfully.")

        except OSError:
            print("Unable to export playlist.")
    def load_playlists(self):
        """Load saved playlists from a text file."""

        try:
            with open("data/playlists.txt", "r", encoding="utf-8") as file:

                playlist = None

                for line in file:
                    line = line.strip()

                    if not line:
                        continue

                    if line.startswith("[") and line.endswith("]"):
                        name = line[1:-1]
                        playlist = self.create_playlist(name)

                    elif playlist is not None:
                        details = line.split(",")

                        if len(details) == 4:
                            name, singer, genre, file_path = details

                            song = Song(name, singer, genre, file_path)
                            playlist.add_song(song)

        except FileNotFoundError:
            print("No saved playlists found.")

    def save_playlists(self):
        """Save all playlists to a text file."""

        with open("data/playlists.txt", "w", encoding="utf-8") as file:

            for playlist in self.playlists:
                file.write(f"[{playlist.name}]\n")

                for song in playlist.songs:
                    file.write(
                        f"{song.name},{song.singer},"
                        f"{song.genre},{song.file_path}\n"
                    )

                file.write("\n")
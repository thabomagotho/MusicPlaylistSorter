class Song:
    """Represent an individual song."""

    def __init__(self, name, singer, genre, file_path=None):
        self.name = name
        self.singer = singer
        self.genre = genre
        self.file_path = file_path
        
class Playlist:
    """Represent a playlist containing multiple songs."""

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        """Add a song to the playlist."""
        
        self.songs.append(song)

    def display_songs(self):
        """Display all songs in the playlist."""

        print(f"\nPlaylist: {self.name}")

        for song in self.songs:
            print(f"{song.name} - {song.singer} ({song.genre})")

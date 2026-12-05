import unittest
from music import Song
from playlist_manager import PlaylistManager


class TestPlaylistManager(unittest.TestCase):

    def setUp(self):
        self.manager = PlaylistManager()

    # Test 1: Create playlist
    def test_create_playlist(self):
        self.manager.create_playlist("Road Trip")

        self.assertEqual(len(self.manager.playlists), 1)
        self.assertEqual(self.manager.playlists[0].name, "Road Trip")

    # Test 2: Add song
    def test_add_song(self):
        playlist = self.manager.create_playlist("Road Trip")
        song = Song("Starboy", "The Weeknd", "Pop", "audio/Starboy.mp3")

        self.manager.add_song("Road Trip", song)

        self.assertEqual(len(playlist.songs), 1)
        self.assertEqual(playlist.songs[0].name, "Starboy")

    # Test 3: Edit song
    def test_edit_song(self):
        self.manager.create_playlist("Road Trip")
        song = Song("Starboy", "The Weeknd", "Pop", "audio/Starboy.mp3")

        self.manager.add_song("Road Trip", song)

        self.manager.edit_song(
            "Road Trip", "Starboy", "New Song", "New Singer", "R&B"
        )

        self.assertEqual(song.name, "New Song")
        self.assertEqual(song.singer, "New Singer")
        self.assertEqual(song.genre, "R&B")

    # Test 4: Remove song
    def test_remove_song(self):
        playlist = self.manager.create_playlist("Road Trip")
        song = Song("Starboy", "The Weeknd", "Pop", "audio/Starboy.mp3")

        self.manager.add_song("Road Trip", song)
        self.manager.remove_song("Road Trip", "Starboy")

        self.assertEqual(len(playlist.songs), 0)

    # Test 5: Delete playlist
    def test_delete_playlist(self):
        self.manager.create_playlist("Road Trip")

        self.manager.delete_playlist("Road Trip")

        self.assertEqual(len(self.manager.playlists), 0)


if __name__ == "__main__":
    unittest.main()
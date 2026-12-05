import os
from authentication import login
from music import Song
from playlist_manager import PlaylistManager
from music_player import MusicPlayer


def display_menu():
    """Display the available menu options."""
    print("\n== WELCOME TO MY MUSIC PLAYLIST SORTER! ==")
    print("1. Create playlist")
    print("2. Import playlist")
    print("3. Display playlists")
    print("4. Add song")
    print("5. Edit song")
    print("6. Remove song")
    print("7. Rename playlist")
    print("8. Delete playlist")
    print("9. Find duplicate songs")
    print("10. Sort playlists")
    print("11. Sort songs")
    print("12. Shuffle songs")
    print("13. Export playlist")
    print("14. Play song")
    print("0. Exit")

def main():
    """Run the music playlist sorter application."""

    if not login():
        return

    manager = PlaylistManager()
    player = MusicPlayer()

    manager.load_playlists()

    while True:
        display_menu()
        choice = input("\nSelect an option: ")

        if choice == "1":
            name = input("Enter playlist name: ")
            manager.create_playlist(name)

        elif choice == "2":
            filename = input("Enter filename (e.g. songs.txt): ")
            name = input("Enter playlist name: ")
            manager.import_playlist(f"data/{filename}", name)

        elif choice == "3":
            manager.display_playlists()

        elif choice == "4":
            playlist_name = input("Enter playlist name: ")
            name = input("Enter song name: ")
            singer = input("Enter singer: ")
            genre = input("Enter genre: ")
            filename = input("Enter MP3 filename: ")

            file_path = f"audio/{filename}"

            if not os.path.isfile(file_path) or not filename.lower().endswith(".mp3"):
                print("Invalid MP3 file.")
            else:
                song = Song(name, singer, genre, file_path)
                manager.add_song(playlist_name, song)

        elif choice == "5":
            playlist_name = input("Enter playlist name: ")
            old_name = input("Enter current song name: ")
            new_name = input("Enter new song name: ")
            singer = input("Enter new singer: ")
            genre = input("Enter new genre: ")

            manager.edit_song(
                playlist_name, old_name,
                new_name, singer, genre
            )

        elif choice == "6":
            playlist_name = input("Enter playlist name: ")
            song_name = input("Enter song name: ")
            manager.remove_song(playlist_name, song_name)

        elif choice == "7":
            old_name = input("Enter current playlist name: ")
            new_name = input("Enter new playlist name: ")
            manager.rename_playlist(old_name, new_name)

        elif choice == "8":
            name = input("Enter playlist name: ")
            manager.delete_playlist(name)

        elif choice == "9":
            manager.display_duplicates()

        elif choice == "10":
            manager.sort_playlists()
            manager.display_playlists()

        elif choice == "11":
            name = input("Enter playlist name: ")
            manager.sort_songs(name)
            manager.display_playlists()

        elif choice == "12":
            name = input("Enter playlist name: ")
            manager.shuffle_songs(name)
            manager.display_playlists()

        elif choice == "13":
            name = input("Enter playlist name: ")
            filename = input("Enter export filename: ")

            if not filename.lower().endswith(".txt"):
              filename += ".txt"

            manager.export_playlist(name, f"data/{filename}")

        elif choice == "14":
                playlist_name = input("Enter playlist name: ")
                song_name = input("Enter song name: ")

                song = manager.find_song(playlist_name, song_name)

                if song is None:
                    print("Song not found.")
                else:
                    player.play_song(song)

                continue

        elif choice == "0":
            manager.save_playlists()
            print("Playlists saved successfully.")
            print("Thank you for using Music Playlist Sorter.")
            break

        else:
            print("Invalid option. Please try again.")

        manager.save_playlists()

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main()
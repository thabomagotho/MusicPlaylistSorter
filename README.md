# Music Playlist Sorter

BY: Thabo Magotho
CSE23-074

## 1. Project Overview

The Music Playlist Sorter is a console-based Python application that allows users to create, organise and manage music playlists. The application uses object-oriented programming, text file storage and the Pygame library for MP3 audio playback.

## 2. Application Features

- User authentication with a maximum of three login attempts.
- Create, rename and delete playlists.
- Add, edit and remove songs.
- Import and export playlists using text files.
- Identify duplicate songs and their associated playlists.
- Sort playlists and songs in ascending alphabetical order.
- Randomly shuffle songs within a playlist.
- Play MP3 audio files.
- Automatically save and load playlists.
- Automated unit testing.

## 3. System Requirements

- Python 3 installed on the computer.
- Python package installer (pip).
- Command Prompt (CMD).
- Pygame Community Edition (pygame-ce).
- MP3 audio files.

The required external library is listed in the `requirements.txt` file and can be installed during the initial setup.

## 4. Installation and Setup

### Step 1: Extract the Project

Extract the submitted ZIP file to a preferred location on your computer.

### Step 2: Open Command Prompt

1. Open the extracted project folder in Windows File Explorer.
2. Ensure that the folder contains the `main.py` file.
3. Click on the File Explorer address bar. ![alt text](image.png)
4. Type `cmd` and press Enter.

This will open Command Prompt directly inside the project directory.

### Step 3: Install Dependencies

Enter the following command:

`python -m pip install -r requirements.txt`

This installs the external library required for audio playback. This step is only required during the initial setup of the Python environment.

### Step 4: Run the Application

Enter the following command:

`python main.py`

The application will start and display the login prompt.

No virtual environment or additional development software, such as Visual Studio Code, is required for this setup.

## 5. Login Credentials

The following credentials are required to access the application:

- Username: `user123`
- Password: `Givemetheykey123`

After three unsuccessful login attempts, the application displays a five-minute lockout message and terminates the program.

## 6. Using the Application

After successfully logging in, the user is presented with a menu containing the following options:

| Option | Description |
|---|---|
| 1 | Create playlist |
| 2 | Import playlist |
| 3 | Display playlists |
| 4 | Add song |
| 5 | Edit song |
| 6 | Remove song |
| 7 | Rename playlist |
| 8 | Delete playlist |
| 9 | Find duplicate songs |
| 10 | Sort playlists |
| 11 | Sort songs |
| 12 | Shuffle songs |
| 13 | Export playlist |
| 14 | Play song |
| 0 | Exit |

### Adding and Playing Songs

1. Place an MP3 file inside the `audio` folder.
2. Create a playlist using option 1.
3. Select option 4 to add a song.
4. Enter the playlist name, song name, singer, genre and MP3 filename, including the `.mp3` extension.
5. Select option 14 to play the song.
6. Enter the playlist name and song name.
7. Press Enter to stop playback and return to the main menu.

### Importing Playlists

Playlist text files must be placed inside the `data` folder. Each song must follow the format:

`Song Name,Singer,Genre,Audio File Path`

For example:

`Starboy,The Weeknd,Pop,audio/Starboy.mp3`

To import a playlist:

1. Select option 2 from the main menu.
2. Enter the filename, including the `.txt` extension.
3. Enter a name for the playlist.

The application will import songs with valid MP3 file paths.

### Exporting Playlists

1. Select option 13 from the main menu.
2. Enter the name of the playlist to export.
3. Enter a filename for the exported playlist.

The application automatically adds the `.txt` extension if it has not been provided. The exported text document is stored inside the `data` folder and can be opened using a text editor such as Notepad.

### Data Storage

All playlists are automatically saved in `data/playlists.txt`. Previously saved playlists are loaded when the application starts.

The application stores song information and audio file locations rather than the audio files themselves.

## 7. Project Structure

| File or Folder | Description |
|---|---|
| main.py | Main application and menu interface. |
| authentication.py | Handles user authentication. |
| music.py | Contains the Song and Playlist classes. |
| playlist_manager.py | Handles playlist and song management. |
| music_player.py | Handles MP3 audio playback. |
| test_playlist.py | Contains automated unit tests. |
| requirements.txt | Lists the required external Python dependency. |
| audio/ | Stores MP3 audio files. |
| data/ | Stores saved, imported and exported playlists. |
| README.md | Contains project documentation and instructions. |

## 8. Automated Testing

The application uses Python's built-in unittest framework to test five features:

- Creating a playlist.
- Adding a song.
- Editing a song.
- Removing a song.
- Deleting a playlist.

### Running the Automated Tests

1. Exit the application by selecting option 0.
2. Ensure Command Prompt is still open inside the project directory.
3. Enter the following command:

   `python -m unittest test_playlist -v`

The terminal will display the results of all five automated tests, indicating whether each test has passed or failed.

All five automated tests passed successfully during development.

## 9. System Limitations

- The application uses a command-line interface rather than a graphical user interface.
- Only MP3 audio files are supported through the application interface.
- Authentication uses predefined credentials.
- The five-minute lockout is represented by a message rather than an enforced timer.
- Audio files must remain in their original locations for playback to work.
- Song attributes should not contain commas because commas are used as separators in the text files.
- The application must be executed from the project directory to correctly locate its audio and data files.
- Installation and execution have been tested on Windows.

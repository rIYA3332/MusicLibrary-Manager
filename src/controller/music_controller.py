from model.library import Library
from model.song import Song
from model.queue import PlayQueue
from model.history import History
from view.music_view import MusicView

class MusicController:
    def __init__(self, library: Library, view: MusicView):
        self.library = library
        self.view = view
        self.queue = PlayQueue()
        self.history = History()

    def start(self):
        self.view.show_welcome()
        running = True
        while running:
            choice = self.view.show_menu()
            if choice == "1":
                self.add_song()
            elif choice == "2":
                self.view.display_songs(self.library.songs)
            elif choice == "3":
                self.filter_by_artist()
            elif choice == "4":
                self.library.playlist.shuffle_recursive()
                print("* Playlist shuffled recursively!")
            elif choice == "5":
                self.library.playlist.print_playlist()
            elif choice == "6":
                song = self.library.playlist.get_current_song()
                if song:
                    self.play_song(song)
                else:
                    print("* Playlist is empty!")
            elif choice == "7":
                song = self.queue.get_next()
                if song:
                    self.play_song(song)
                else:
                    print("* Queue is empty!")
            elif choice == "8":
                song = self.library.playlist.play_previous()
                if song:
                    self.play_song(song)
            elif choice == "9":
                last = self.history.last_played()
                if last:
                    print(f"* Last played: {last}")
                else:
                    print("* No song played yet!")
            elif choice == "10":
                running = False
            else:
                print("* Invalid choice!")
        self.view.show_exit()

    def add_song(self):
        title = self.view.get_input("Enter title: ")
        artist = self.view.get_input("Enter artist: ")
        album = self.view.get_input("Enter album: ")
        dur_str = self.view.get_input("Duration (mm ss): ")
        minutes, seconds = map(int, dur_str.split())
        duration = minutes + seconds / 60.0
        song = Song(title, artist, album, duration)
        self.library.add_song(song)
        print(f"* Song added: {song.title}")

    def filter_by_artist(self):
        artist = self.view.get_input("Enter artist to filter: ")
        filtered = self.library.filter_by_artist(artist)
        self.view.display_songs(filtered)

    def play_song(self, song):
        print(f"* Now playing: {song}")
        self.history.push(song)
        self.library.playlist.play_next()

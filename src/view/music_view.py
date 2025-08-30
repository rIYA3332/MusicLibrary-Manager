class MusicView:
    def show_welcome(self):
        print("\n" + "╔" + "═" * 50 + "╗")
        print("║" + " " * 50 + "║")
        print("║" + "      *** WELCOME TO MUSIC MANAGER ***      " + "║")
        print("║" + " " * 50 + "║")
        print("║" + "  Manage your songs, playlists, and library  " + "║")
        print("║" + " " * 50 + "║")
        print("║" + "   Add, Play, Shuffle, and Enjoy Music!    " + "║")
        print("║" + " " * 50 + "║")
        print("╚" + "═" * 50 + "╝\n")
        print("Hello there! ")
        print("This Music Playlist Manager will help you organize your songs,")
        print("create playlists, shuffle your favorite tracks, and keep track")
        print("of your listening history—all from this interactive interface.")
        print("-" * 60)
        print("Let's get started!\n")

    def show_menu(self):
        print("\n*** MAIN MENU ***")
        print("1 - Add a New Song")
        print("2 - View All Songs")
        print("3 - Filter Songs by Artist")
        print("4 - Shuffle Playlist")
        print("5 - Show Playlist")
        print("6 - Play Current Song")
        print("7 - Play Next Song (Queue)")
        print("8 - Previous Song")
        print("9 - Play History")
        print("10 - Exit")
        return input("\nEnter your choice: ")

    def get_input(self, prompt):
        return input(prompt)

    def display_songs(self, songs):
        if not songs:
            print("\n* No songs available!")
        else:
            print("\nYour Songs:")
            for s in songs:
                print(f" - {s}")

    def show_exit(self):
        print("\n╔" + "═" * 50 + "╗")
        print("║    *** THANK YOU FOR VISITING MUSIC MANAGER! ***    ║")
        print("║       Hope you enjoy your playlists!                ║")
        print("╚" + "═" * 50 + "╝\n")
        print(":) See you next time!")

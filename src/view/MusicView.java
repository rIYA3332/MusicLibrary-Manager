package view;

import model.Song;
import java.util.List;
import java.util.Scanner;

public class MusicView {
    private Scanner sc = new Scanner(System.in);

    public void showWelcome() {
        System.out.println("\n╔════════════════════════════════════════╗");
        System.out.println("║      *** WELCOME TO MUSIC MANAGER ***    ║");
        System.out.println("╚════════════════════════════════════════╝\n");
        System.out.println("Hi there! What would you like to do today?");
        System.out.println("----------------------------------------");
    }

    public void showMenu() {
        System.out.println("\n* MAIN MENU *");
        System.out.println("1 - Add a New Song");
        System.out.println("2 - View All Songs");
        System.out.println("3 - Filter Songs by Artist");
        System.out.println("4 - Shuffle Playlist");
        System.out.println("5 - Show Playlist");
        System.out.println("6 - Play Current Song");
        System.out.println("7 - Play Next Song (Queue)");
        System.out.println("8 - Previous Song");
        System.out.println("9 - Exit");
        System.out.print("\nEnter your choice: ");
    }

    public String getInput(String prompt) {
        System.out.print(prompt);
        return sc.nextLine();
    }

    public void displayAllSongs(List<Song> songs) {
        if (songs.isEmpty()) {
            System.out.println("\n⚠️  No songs available!");
        } else {
            System.out.println("\n* Your Songs:");
            for (Song s : songs) {
                System.out.println(" - " + s);
            }
        }
    }

    public void playSong(Song song) {
        if (song == null) return;
        System.out.println("\n▶️  Now Playing: " + song.getTitle() + " - " + song.getArtist());
        for (int i = 0; i <= 10; i++) {
            String bar = "[" + "#".repeat(i) + ".".repeat(10 - i) + "]";
            System.out.print(bar + " " + (i * 10) + "%\r");
            try { Thread.sleep(300); } catch (InterruptedException e) { e.printStackTrace(); }
        }
        System.out.println("\n✅ Song Finished!\n");
    }

    public void showExit() {
        System.out.println("\n╔════════════════════════════════════════╗");
        System.out.println("║    *** THANK YOU FOR VISITING MUSIC MANAGER! ***  ║");
        System.out.println("║       Hope you enjoy your playlists!        ║");
        System.out.println("╚════════════════════════════════════════╝\n");
        System.out.println("👋 See you next time!");
    }

    public void showMessage(String message) {
        System.out.println("\n" + message + "\n");
    }
}
// sds
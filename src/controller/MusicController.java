package controller;

import model.Library;
import model.Song;
import view.MusicView;

import java.util.List;

public class MusicController {
    private Library library;
    private MusicView view;

    public MusicController(Library library, MusicView view) {
        this.library = library;
        this.view = view;
    }

    public void start() {
        view.showWelcome();
        boolean running = true;
        while (running) {
            view.showMenu();
            String choiceStr = view.getInput("");
            int choice;
            try { choice = Integer.parseInt(choiceStr); } 
            catch (NumberFormatException e) { System.out.println("⚠️  Invalid input!"); continue; }

            switch (choice) {
                case 1: addSong(); break;
                case 2: view.displayAllSongs(library.getSongs()); break;
                case 3: filterByArtist(); break;
                case 4: library.shufflePlaylist(); System.out.println("🔀 Playlist shuffled!"); break;
                case 5: library.getPlaylist().printPlaylist(); break;
                case 6: view.playSong(library.getPlaylist().getCurrentSong()); break;
                case 7: view.playSong(library.playNextFromQueue()); break;
                case 8: view.playSong(library.previousSong()); break;
                case 9: running = false; break;
                default: System.out.println("⚠️  Invalid choice!"); 
            }
        }
        view.showExit();
    }

    private void addSong() {
        String title = view.getInput("Enter title: ");
        String artist = view.getInput("Enter artist: ");
        String album = view.getInput("Enter album: ");
        String dur = view.getInput("Duration (mm ss): ");
        String[] parts = dur.split(" ");
        int min = Integer.parseInt(parts[0]);
        int sec = Integer.parseInt(parts[1]);
        double duration = min + sec / 60.0;
        Song song = new Song(title, artist, album, duration);
        library.addSong(song);
        System.out.println("✅ Song added: " + song.getTitle());
    }

    private void filterByArtist() {
        String artist = view.getInput("Enter artist to filter: ");
        List<Song> filtered = library.filterByArtist(artist);
        if (filtered.isEmpty()) System.out.println("⚠️  No songs found for: " + artist);
        else view.displayAllSongs(filtered);
    }
}

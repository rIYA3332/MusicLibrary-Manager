package model;

import java.util.ArrayList;
import java.util.List;

public class Library {
    private List<Song> songs;

    public Library() {
        songs = new ArrayList<>();
    }

    public void addSong(Song song) { songs.add(song); }
    public List<Song> getSongs() { return songs; }

    public List<Song> filterByArtist(String artist) {
        List<Song> result = new ArrayList<>();
        for (Song s : songs) {
            if (s.getArtist().equalsIgnoreCase(artist)) result.add(s);
        }
        return result;
    }

    // Placeholder playlist and queue methods
    public Playlist getPlaylist() { return new Playlist(); }
    public void shufflePlaylist() {}
    public void playSong(Song song) {}
    public Song playNextFromQueue() { return null; }
    public Song previousSong() { return null; }
}

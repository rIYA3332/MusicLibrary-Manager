package model;

public class Song {
    private String title;
    private String artist;
    private String album;
    private double duration; // in minutes

    public Song(String title, String artist, String album, double duration) {
        this.title = title;
        this.artist = artist;
        this.album = album;
        this.duration = duration;
    }

    public String getTitle() { return title; }
    public String getArtist() { return artist; }
    public String getAlbum() { return album; }
    public double getDuration() { return duration; }

    @Override
    public String toString() {
        int minutes = (int) duration;
        int seconds = (int) ((duration - minutes) * 60);
        return title + " - " + artist + " [" + minutes + ":" + (seconds < 10 ? "0" : "") + seconds + "]";
    }
}

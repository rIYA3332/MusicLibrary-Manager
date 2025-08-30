# model/library.py
from model.song import Song
from model.playlist import Playlist


class Library:
    def __init__(self):
        self.songs = []
        self.playlist = Playlist()

    def add_song(self, song: Song):
        self.songs.append(song)
        self.playlist.add_song(song)

    def filter_by_artist(self, artist):
        return [s for s in self.songs if s.artist.lower() == artist.lower()]

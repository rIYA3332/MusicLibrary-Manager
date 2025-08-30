class Song:
    def __init__(self, title, artist, album, duration):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration  # in minutes

    def __str__(self):
        minutes = int(self.duration)
        seconds = int((self.duration - minutes) * 60)
        return f"{self.title} - {self.artist} [{minutes}:{seconds:02d}]"

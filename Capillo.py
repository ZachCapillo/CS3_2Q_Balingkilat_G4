#Zach Radix P. Capillo
from Perez import Song

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        if isinstance(song, Song):
            self.songs.append(song)
            return True
        return False

    def getBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    def getAll(self):
        return self.songs

    def removeBy(self, title):
        song = self.getBy(title)

        if song is not None:
            self.songs.remove(song)
            return True
        return False

    def count(self):
        return len(self.songs)

#Lloydrie A. Perez
class Song:
    def __init__(self, title, artist, album, duration, genre):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.genre = genre

    def __str__(self):
        return f"{self.title} - {self.artist}"



song1 = Song(
    "Loose",
    "Daniel Caesar",
    "Freudian",
    "3:45",
    "R&B"
)

song2 = Song(
    "Why'd You Only Call Me When You're High?",
    "Arctic Monkeys",
    "AM",
    "2:41",
    "Indie Rock"
)

song3 = Song(
    "Our First Time",
    "Bruno Mars",
    "Doo-Wops & Hooligans",
    "4:03",
    "R&B"
)


print(song1)
print(song2)
print(song3)

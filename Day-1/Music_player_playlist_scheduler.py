class Track:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist

        m, s = duration.split(":")
        self.seconds = int(m) * 60 + int(s)

    def get_duration(self):
        return f"{self.seconds // 60}:{self.seconds % 60:02d}"

    def __str__(self):
        return f"{self.title} - {self.artist} ({self.get_duration()})"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = []

    def add(self, track):
        self.tracks.append(track)

    def total_duration(self):
        total = sum(t.seconds for t in self.tracks)
        return f"{total // 60}:{total % 60:02d}"

    def longest(self):
        return max(self.tracks, key=lambda t: t.seconds)

    def shortest(self):
        return min(self.tracks, key=lambda t: t.seconds)

    def average(self):
        total = sum(t.seconds for t in self.tracks)
        avg = total // len(self.tracks)
        return f"{avg // 60}:{avg % 60:02d}"

    def under(self, sec):
        return [t.title for t in self.tracks if t.seconds < sec]


tracks = [
    Track("Blinding Lights", "The Weeknd", "3:20"),
    Track("Levitating", "Dua Lipa", "3:23"),
    Track("Stay", "Kid LAROI", "2:21"),
]

playlist = Playlist("My Playlist")

for t in tracks:
    playlist.add(t)

print(tracks[0])
print("Total:", playlist.total_duration())
print("Longest:", playlist.longest())
print("Shortest:", playlist.shortest())
print("Average:", playlist.average())
print("Under 200 sec:", playlist.under(200))
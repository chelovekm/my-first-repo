#  Класс элемента коллекции
class Song:
    def __init__(self, title: str, artist: str):
        self.title = title
        self.artist = artist

# Конкретный итератор
class PlaylistIterator:
    def __init__(self, songs: list):
        self._songs = songs
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._songs):
            song = self._songs[self._index]
            self._index += 1
            return song
        raise StopIteration

# Плейлист
class Playlist:
    def __init__(self):
        self._songs = []

    def add_song(self, song: Song):
        self._songs.append(song)

    def __iter__(self):
        # Возвращаем объект итератора для нашей коллекции
        return PlaylistIterator(self._songs)

# Пример использования:
print("\nПаттерн: Итератор")
my_playlist = Playlist()
my_playlist.add_song(Song("Bohemian Rhapsody", "Queen"))
my_playlist.add_song(Song("Hotel California", "Eagles"))
my_playlist.add_song(Song("Stairway to Heaven", "Led Zeppelin"))

# Обходим коллекцию с помощью созданного итератора цикл for вызывает __iter__ и __next__
for track in my_playlist:
    print(f"Сейчас играет: {track.artist} — {track.title}")

import random

class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add_song(self, song):
        node = Node(song)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        if not self.current:
            self.current = self.head

    def remove_song(self, song_title):
        node = self.head
        while node:
            if node.song.title == song_title:
                if node.prev:
                    node.prev.next = node.next
                else:
                    self.head = node.next
                if node.next:
                    node.next.prev = node.prev
                else:
                    self.tail = node.prev
                if self.current == node:
                    self.current = self.current.next or self.head
                return True
            node = node.next
        return False

    def get_current_song(self):
        return self.current.song if self.current else None

    def play_next(self):
        if self.current:
            self.current = self.current.next or self.head
        return self.get_current_song()

    def play_previous(self):
        if self.current:
            self.current = self.current.prev or self.tail
        return self.get_current_song()

    def shuffle_recursive(self):
        """Recursive shuffle using divide and conquer"""
        nodes = []
        node = self.head
        while node:
            nodes.append(node.song)
            node = node.next

        def shuffle(lst):
            if len(lst) <= 1:
                return lst
            mid = len(lst) // 2
            left = shuffle(lst[:mid])
            right = shuffle(lst[mid:])
            result = []
            while left or right:
                if left and (not right or random.random() < 0.5):
                    result.append(left.pop(0))
                elif right:
                    result.append(right.pop(0))
            return result

        shuffled_songs = shuffle(nodes)
        self.head = self.tail = self.current = None
        for song in shuffled_songs:
            self.add_song(song)

    def print_playlist(self):
        """Prints the playlist with numbering and highlights the current song"""
        if not self.head:
            print("\nPlaylist is empty!")
            return

        print("\nCurrent Playlist:")
        print("-" * 50)
        node = self.head
        index = 1
        while node:
            current_marker = " <-- Now Playing" if node == self.current else ""
            print(f"{index}. {node.song}{current_marker}")
            node = node.next
            index += 1
        print("-" * 50)

from collections import deque
import heapq

class PlayQueue:
    def __init__(self):
        self.queue = deque()
        self.priority_queue = []

    def enqueue(self, song):
        self.queue.append(song)

    def dequeue(self):
        return self.queue.popleft() if self.queue else None

    def add_priority(self, song, priority=1):
        # Negative priority because heapq is min-heap
        heapq.heappush(self.priority_queue, (-priority, song))

    def get_next(self):
        if self.priority_queue:
            return heapq.heappop(self.priority_queue)[1]
        return self.dequeue()

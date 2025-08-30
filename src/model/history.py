class History:
    def __init__(self):
        self.stack = []

    def push(self, song):
        self.stack.append(song)

    def pop(self):
        return self.stack.pop() if self.stack else None

    def last_played(self):
        return self.stack[-1] if self.stack else None

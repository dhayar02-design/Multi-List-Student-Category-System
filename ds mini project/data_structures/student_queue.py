class StudentQueue:
    def __init__(self):
        self.queue = []
    
    def enqueue(self, student):
        self.queue.append(student)
    
    def dequeue(self):
        return self.queue.pop(0) if self.queue else None
    
    def front(self):
        return self.queue[0] if self.queue else None
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def size(self):
        return len(self.queue)
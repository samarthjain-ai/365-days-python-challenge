from collections import deque

class Queue:

    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)
        print(item, "added")

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print(self.queue.popleft(), "removed")

    def display(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Queue:", list(self.queue))

    def is_empty(self):
        return len(self.queue) == 0

    def get_front(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Front:", self.queue[0])

    def get_rear(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Rear:", self.queue[-1])


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()
q.get_front()
q.get_rear()

q.dequeue()

q.display()
q.get_front()
q.get_rear()

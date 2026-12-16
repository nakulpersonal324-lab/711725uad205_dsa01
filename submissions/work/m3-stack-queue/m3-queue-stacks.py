class MyQueue:
    def __init__(self):
        self.inbox = []   # new items are pushed here
        self.outbox = []  # items leave from the top of this one

    def push(self, x):
        self.inbox.append(x)

    def pop(self):
        self._move()
        return self.outbox.pop()

    def peek(self):
        self._move()
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox

    def _move(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())


q = MyQueue()
q.push(1)
q.push(2)
print(q.peek())   # Prints: 1
print(q.pop())    # Prints: 1
print(q.empty())  # Prints: False

class MyQueue:
    def __init__(self):
        self.inbox = []  
        self.outbox = []  

    def push(self, x):
        self.inbox.append(x)

    def pop(self):
        self._transfer()
        return self.outbox.pop()

    def peek(self):
        self._transfer()
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox

    def _transfer(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

q = MyQueue()
q.push(1)
q.push(2)
print(q.peek())   # Prints: 1
print(q.pop())    # Prints: 1
print(q.empty())  # Prints: False

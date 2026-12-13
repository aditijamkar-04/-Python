
# Stack Implementation Using Class

class Stack_Implementation:
    def __init__(self):
        self.stack = []

    def push(self, element):
        self.stack.append(element)
        return self.stack

    def pop(self):
        if self.isempty():
            return "Stack is empty. We cannot pop."

        else:
            self.stack.pop()
            return self.stack

    def isempty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False

    def peep(self):
        if self.isempty():
            return "Stack is empty."

        return self.stack[-1], self.stack


# Stack Object

s = Stack_Implementation()

print(s.push(10))
print(s.push(20))

print(s.pop())
print(s.pop())
print(s.pop())

print(s.push(20))
print(s.push(30))

print(s.peep())


# Queue Implementation Using Class

class Queue_Implementation:
    def __init__(self):
        self.queue = []

    def enqueue(self, element):
        self.queue.append(element)
        return self.queue

    def dequeue(self):
        if self.isempty():
            return "Queue is empty. We cannot remove."

        else:
            self.queue.pop(0)
            return self.queue

    def isempty(self):
        if len(self.queue) == 0:
            return True
        else:
            return False

    def peep(self):
        if self.isempty():
            return "Queue is empty."

        return self.queue[-1]


# Queue Object

q = Queue_Implementation()

print(q.enqueue(10))
print(q.enqueue(20))

print(q.dequeue())

print(q.enqueue(25))

print(q.peep())

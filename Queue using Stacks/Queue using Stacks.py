# Day 31: Implement Queue using Stacks (LC #232) — FIFO queue simulation.
class Queue():
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def enQueue(self,element): # Time Complexity - O(N)
        if not self.stack1:
            self.stack1.append(element)
        else:
            while (self.stack1):
                self.stack2.append(self.stack1.pop())
            self.stack1.append(element)
            while (self.stack2):
                self.stack1.append(self.stack2.pop())

    def deQueue(self): #Time Complexity O(1)
        if self.stack1:
            return self.stack1.pop()
        else:
            return "Queue is empty"

    def print(self):
        print(f"Stack1: {self.stack1}")
        print(f"Stack2: {self.stack2}")


Myqueue = Queue()
el1= input("Enter element: ")
Myqueue.enQueue(el1)
Myqueue.print()
el2 = input("Enter element: ")
Myqueue.enQueue(el2)
Myqueue.print()
el3 = input("Enter element: ")
Myqueue.enQueue(el3)
Myqueue.print()
print(f"Dequeued: {Myqueue.deQueue()}")
Myqueue.print()

# Stack
class Stack:
    def __init__(self):
        self.stack = []

    def push(self,element):
        self.stack.append(element)

    def peek(self):
        size = len(self.stack)
        if (size > 0):
            return self.stack[size-1]
        else:
            return -1

    #Alternative way of writing peek (AI)
    def peekAI(self):
        if not self.stack:
            return "Stack is empty"
        else:
            return self.stack[-1] # Because from RHS index of last element is -1

    def pop(self):
        if not self.stack:
            return "Stack is empty"
        else:
            return self.stack.pop()


my_stack = Stack() # Creating a Stack object
my_stack.push("Avengers")
my_stack.push("Black Panther")
my_stack.push("Interstellar")
item1 = my_stack.peekAI()
item2 = my_stack.pop()
item3 = my_stack.pop()
print(f"Popped item: {item1}")
print(f"Popped item: {item2}")
print(f"Popped item: {item3}")
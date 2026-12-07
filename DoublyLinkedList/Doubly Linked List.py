#Doubly Linked List
class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class doublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def prepend(self,data):
        node = Node(data)

        if (self.head == None):
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

    def append(self,data):
        node = Node(data)

        if (self.tail == None):
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def print(self):
        current = self.head
        while (current != None):
            if (current == self.tail):
                print(f"{current.data}", end = " ")
            else:
                print(f"{current.data} <->", end = " ")
            current = current.next

MyDDL = doublyLinkedList()

MyDDL.prepend(1)
MyDDL.prepend(2)
MyDDL.append(3)
MyDDL.prepend(4)
MyDDL.print()


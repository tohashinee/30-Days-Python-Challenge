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
    
    def popback(self):
        if (self.tail==None):
            return -1
        else:
            self.poppeditem = self.tail.data
            if (self.head==self.tail):
                self.head=self.tail=None
            else:
                self.tail.prev.next = None
                self.tail = self.tail.prev
            return self.poppeditem

    def popfront(self):
        if (self.head==None):
            return -1
        else:
            self.poppeditem = self.head.data
            if (self.head==self.tail):
                self.head = self.tail = None
            else:
                self.head.next.prev = None
                self.head = self.head.next
        return self.poppeditem

    def insertatgivenpos(self,pos,data):
        current = self.head
        count = 0
        while (current != None):
            count = count+1
            current = current.next
        if (pos < 0 ) or (pos > count):
            print("Invalid Index \n")
        elif (pos==0):
            self.prepend(data)
        elif(pos == count):
            self.append(data)
        else:
            node = Node(data)
            current = self.head
            for i in range(pos-1):
                previous = current
                current = current.next
            previous.next = node
            current.prev = node
            node.prev = previous
            node.next = current

    def print(self):
        current = self.head
        while (current != None):
            if (current == self.tail):
                print(f"{current.data}", end = " ")
            else:
                print(f"{current.data} <->", end = " ")
            current = current.next
        print("\n")

MyDDL = doublyLinkedList()

MyDDL.prepend(1)
MyDDL.prepend(2)
MyDDL.append(3)
MyDDL.prepend(4)
MyDDL.append(5)
MyDDL.popfront()
MyDDL.print()
MyDDL.insertatgivenpos(3,10)
MyDDL.print()
MyDDL.popback()
MyDDL.insertatgivenpos(200,-2)
MyDDL.print()


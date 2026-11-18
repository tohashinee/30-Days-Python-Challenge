# Linked List 
class Node:
    def __init__(self,value):
        self.data = value
        self.pointer = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insertAtHead(self,dataitem):
        node = Node(dataitem)
        if self.head == None:
            self.head = self.tail = node # This provides the new location head should point to in memory
        else:
            node.pointer = self.head
            self.head = node
        return "Inserted at Front"

    def insertAtTail(self,dataitem):
        node = Node(dataitem)
        if self.head == None:
            self.head = self.tail = node
        else:
            self.tail.pointer = node
            self.tail = node
            return "Inserted at Tail"

    def print(self):
        self.current = self.head
        while self.current != None:
            print(f"{self.current.data}\t",end = "")
            self.current = self.current.pointer
        print("")

    def pop_front(self):
        if self.head == None:
            print("Linked List is empty")
        else:
            self.poppeddata = self.head.data
            self.head = self.head.pointer
            print(f"Popped Data: {self.poppeddata}")

    def pop_back(self):
        if self.head ==None:
            print ("Linked List is empty")
        elif self.head == self.tail:
            self.poppeddata = self.tail.data
            self.head = self.tail = None
            print(f"Popped Data: {self.poppeddata}")
        else:
            self.current = self.head
            while self.current.pointer != self.tail:
                self.current = self.current.pointer
            self.poppeddata = self.tail.data
            self.tail = self.current
            self.current.pointer = None
            print(f"Popped Data: {self.poppeddata}")

    def insert(self,item,pos):
        if pos < 0:
            print("Invalid Position Value")
            return
        elif pos ==0:
            self.insertAtHead(item)
            return
        else:
            self.current = self.head
            for i in range(pos-1):
                if self.current is None:
                    print("Index out of bounds")
                    return
                self.current = self.current.pointer

            if self.current is None:
                print("Index out of bounds")
                return

            if self.current == self.tail:
                self.insertAtTail(item)
                return

            node = Node(item)
            node.pointer = self.current.pointer
            self.current.pointer = node




    def search(self,item):
        if self.head == None:
            print("Linked List is empty")
            return
        else:
            self.current = self.head
            found = False
            while self.current != None :
                if self.current.data == item:
                    found = True
                    break
                else:
                    self.current = self.current.pointer
        if found:
            print(f"{item} has been found")
        else:
            print(f"{item} does not exist")


MyList = LinkedList()
MyList.insertAtHead(40)
MyList.insertAtHead(50)
MyList.insertAtHead(70)
MyList.print()
MyList.insertAtTail(20)
MyList.print()
MyList.insertAtTail(80)
MyList.print()
MyList.pop_front()
MyList.print()
MyList.pop_back()
MyList.print()
MyList.insert(100,2)
MyList.print()
MyList.insert(200,6)
MyList.insert(39,1)
MyList.print()
MyList.search(40)
MyList.search(60)
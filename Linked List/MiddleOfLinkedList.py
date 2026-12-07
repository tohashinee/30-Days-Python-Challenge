class Node:
    def __init__(self):
        self.value = None
        self.pointer = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insertAtTail(self,val):
        self.NewNode = Node()
        if self.head == None:
            self.head = self.tail = self.NewNode
            self.NewNode.value = val
        else:
            self.tail.pointer = self.NewNode
            self.NewNode.value = val
            self.tail = self.NewNode

    def buildalinkedlist(self, myList):
        for i in myList:
            self.insertAtTail(i)

    def printList(self):
        if self.head == None:
            print("Linked List is empty")
        else:
            self.current = self.head
            while self.current.pointer != None:
                print(f"{self.current.value}", end = "->")
                self.current = self.current.pointer
            print(self.current.value)

    def middleOfLinkedList(self):  # We find the middle of the LinkedList in a single pass. Touching each node once in one pass avoids re-reading nodes from memory if the list is large.
        if self.head == None:
            print("Linked List is empty")
        else:
            fast = self.head
            slow = self.head
            while (fast!=None) and (fast.pointer != None):
                slow = slow.pointer
                fast = fast.pointer.pointer

            print(slow.value)

    
List = [1,2,3,4,5,6,7,8,9,10]
MyLinkedList = LinkedList()
MyLinkedList.buildalinkedlist(List)
MyLinkedList.printList()
MyLinkedList.middleOfLinkedList()
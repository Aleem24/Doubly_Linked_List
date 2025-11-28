class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
    def insert_at_begining(self,data):
        new_node = Node(data)
        if self.head is not None:
            self.head.prev = new_node
            new_node.next = self.head
        self.head = new_node

    def insert_at_end(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return 
        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp
        
    def display_forward(self):
        temp = self.head
        print(f"Forward: ", end=" ")
        while temp:
            print(temp.data, end="<=>")
            temp = temp.next
        

dll = DoublyLinkedList()
dll.insert_at_begining(10)
dll.insert_at_begining(30)
dll.insert_at_end(-300)
dll.insert_at_end(-500)

dll.display_forward()
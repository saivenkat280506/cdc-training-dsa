class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None


    def enqueue(self,value):
        new_node = Node(value)
        if(self.head==None):
            self.head = new_node
        else:
            current = self.head
            while(current.next!=None):
                current = current.next
            current.next =new_node

    def dequeue(self):
        if(self.is_empty()):
            print("list is empty")
        else:
            current = self.head
            temp = current.next
            current.next = None
            self.head = temp

    def is_empty(self):
        return self.head == None
    
    def display(self):
        current = self.head
        while(current!=None):
            print(current.value,"-->",end="")
            current = current.next
        print(None)
    

link = Linkedlist()
link.enqueue(10)
link.enqueue(20)
link.enqueue(30)
link.enqueue(40)
link.enqueue(50)
link.enqueue(60)
link.dequeue()
link.display()
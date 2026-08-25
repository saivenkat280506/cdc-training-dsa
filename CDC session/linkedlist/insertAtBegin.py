class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None
    
    '''
    def insert_at_front(self,value):
        new_node = Node(value)
        if(self.head==None):
            self.head = new_node
        else:
            new_node.next = self.head
            self.head =new_node
    '''

    def insert_at_end(self,value):
        new_node = Node(value)
        if(self.head==None):
            self.head = new_node
        else:
            current = self.head
            while(current.next!=None):
                current = current.next
            current.next =new_node

    def display(self):
        current = self.head
        while(current!=None):
            print(current.value)
            current = current.next

    

link = Linkedlist()
link.insert_at_end(10)
link.insert_at_end(20)
link.insert_at_end(30)
link.insert_at_end(40)
link.insert_at_end(50)
link.display()
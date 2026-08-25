class Node:
    def __init__(self,value):
        self.value=value
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    def push(self,value):
        newnode=Node(value)
        if(self.is_empty()):
            self.head = newnode
            self.tail = newnode
        else:
            self.tail.next = newnode
            newnode.prev = self.tail
            self.tail = newnode


    def pop(self):
        if(self.is_empty()):
            print("list is empty")
        else:
            current = self.head
            prev = self.head
            if(current.next==None):
                self.head = None
            else:
                while(current.next!= None):
                    prev = current
                    current = current.next
                prev.next = None

    def is_empty(self):
        return self.head == None
    
    def top(self):
        if(self.is_empty()):
            print("empty")
        else:
            return self.tail.value

    def display(self):
        current = self.head
        while(current!=None):
            print(current.value,"-->",end="")
            current = current.next

link = LinkedList()
link.push(10)
link.push(20)
link.push(30)
link.push(40)
link.push(50)
link.display()
link.pop()
link.pop()
print(link.top())
link.display()

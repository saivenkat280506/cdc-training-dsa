class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None

    def insert_at_front(self,value):
        new_node = Node(value)
        if(self.head==None):
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = None
            self.tail = None

    # def insert_at_front(self,value):
    #     newnode=Node(value)
    #     if(self.is_empty()):
    #         self.head = newnode
    #         self.tail = newnode
    #     else:
    #         newnode.next=self.head
    #         self.head.prev = newnode
    #         self.head = newnode

    def insert_at_back(self,value):
        newnode=Node(value)
        if(self.is_empty()):
            self.head = newnode
            self.tail = newnode
        else:
            self.tail.next = newnode
            newnode.prev = self.tail
            self.tail = newnode

    def insert_at_index(self,index,value):
        newnode=Node(value)
        if(self.is_empty()):
            print("list is empty")
        else:#1<->2<->3<->4<->5 curr=2,nenwode=3,temp=4
            current=self.head
            while(current!=None and current.value!=index):
                current=current.next
            if(current==None):
                print("key not found")
            elif(current.next==None):
                current.next=newnode
                newnode.prev=current
            else:
                temp=current.next#4
                current.next=newnode#3
                newnode.prev=current
                newnode.next=temp
                temp.prev=newnode
    def is_empty(self):
        return self.head == None

    def display(self):
        current = self.head
        while(current != None):
            print(current.value,"<->",end="")
            current = current.next  
        print(None)

link = Linkedlist()
link.insert_at_back(10)
link.insert_at_back(20)
link.insert_at_back(30)
link.insert_at_back(40)
link.insert_at_back(50)
link.insert_at_index(2,25)
link.display()


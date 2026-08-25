class Node:
    def __init__(self,value):
        self.value=value
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None 
    def insert_at_index(self,index,value):
    
        new_node=Node(value)
        if(index==0):
            new_node.next=self.head
            self.head=new_node
        else:
            current=self.head
            prev=None
            count=0
            while(current!=None and count<index):
                prev=current
                current=current.next
                count+=1
            if(current==None and count<index):
                print("index out of range")
            else:
                prev.next=new_node
                new_node.next=current

    def display(self):
        current=self.head
        while(current!=None):
            print(current.value)
            current=current.next        


















            
        
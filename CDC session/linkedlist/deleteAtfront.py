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
            self.head =new_node

    
    # def delete_at_front(self):
    #     if(self.is_empty()):
    #         print("list is empty")
    #     else:
    #         current = self.head
    #         temp = current.next
    #         current.next = None
    #         self.head = temp

    # def delete_at_back(self):
    #     if(self.is_empty()):
    #         print("list is empty")
    #     else:
    #         current = self.head
    #         prev = self.head
    #         if(current.next==None):
    #             self.head = None
    #         else:
    #             while(current.next!= None):
    #                 prev = current
    #                 current = current.next
    #             prev.next = None
    
    def delete_at_index(self,key):
        if(self.is_empty()):
            print("list is empty")
        else:
            current = self.head
            prev = None
            #serach for the key element which is deleting element
            while(current!=None and current.value!=key):
                prev=current
                current=current.next
            #if key was not found in the list 
            if(current==None):
                print("key not found")
            #if key is found and need to delete the same element
            if(current.next==None):
                current=None
            #if the key is in the middle or last of the list 
            else:
                temp=current.next
                prev.next=temp
                current.next=None
                current=None 
    def is_empty(self):
        return self.head == None

    def display(self):
        current = self.head
        while(current != None):
            print(current.value)
            current = current.next
link = Linkedlist()
link.insert_at_front(50)
link.insert_at_front(40)
link.insert_at_front(30)
link.insert_at_front(20)
link.insert_at_front(10)
link.display()
print()
link.delete_at_index(30)
link.display()
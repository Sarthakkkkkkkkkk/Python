class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev=prev
        self.item=item
        self.next=next
#class SLL to implement DLL with init() method to create and initiliase start reference variable        
class DLL:
    def __init__(self,start=None):
        self.start=start
     #method to check if the linked list is empty in SLL class
    def is_empty(self):
        return self.start==None
     #defining a method insert_at_start() to insert an element at the starting of the list
    def insert_at_start(self,data):
        n=Node(None,data,self.start)
        if not self.is_empty():
            self.start.prev=n
        self.start=n            
      #defining a method insert_at_last() to insert an element at the end of the list
    def insert_at_last(self,data):
        temp=self.start
        if self.start!=None:
            while temp.next is not None:
                temp=temp.next   
        n=Node(temp,data)
        if temp==None:
            self.start=n
        else:    
             temp.next=n 
    #in class DLL define a method search() to find the node with specific element value
    def search(self,data):
        temp=self.start
        while temp is not None:
            if temp.item==data:
                return temp         
            temp=temp.next
        return None
    #in class DLL define a method insert_after() to insert new node after the given node
    def insert_after(self,temp,data):
        if temp is not None:
            n=Node(temp,data,temp.next)
            if temp.next is not None:
                temp.next.prev=n
            temp.next=n
    #function to print all the elements of list
    def print(self):
        temp=self.start
        while temp is not None:
            print(temp.item,end=' ')  
            temp=temp.next
     #defining the method delete_first() to delete first element from the list
    def delete_first(self):
        if self.start is not None:
            self.start=self.start.next
            if self.start is not None:
                self.start.prev=None
    #defining the method delete_last() to delete last element from the list
    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next is None:
            self.start=None
        else:
            temp=self.start
            while temp.next is not None:
                temp=temp.next
            temp.prev.next=None
    #defining the method delete_item() to delete specific element in the list
    def delete_item(self):
        if self.start is None:
            pass
        
        else:
            temp=self.start
            while temp is not None:
                    if temp.item==data:
                        if temp.next is not None:
                            temp.next.prev=temp.prev
                        if temp.prev is not None:
                            temp.prev.next=temp.next
                        else:
                            self.start=temp.next
                        break    
                    temp=temp.next
    #Iterator
    def __iter__(self):
        return DLLIterator(self.start)
class DLLIterator:
    def __init__(self,start):
        self.current=start
    def __iter__(self):
        return self
    def __next__(self):
        if not self.current:
            raise StopIteration
        data=self.current.item
        self.current=self.current.next
        return data
mylist=DLL()
mylist.insert_at_start(10)
mylist.insert_at_last(20)
mylist.insert_after(mylist.search(10),15)
for x in mylist:
    print(x,end=' ')
print()                                







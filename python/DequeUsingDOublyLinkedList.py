#class Node with instance object member variables prev, item and next
class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev=prev
        self.item=item
        self.next=next
#class deque to implement doubly linked list concept, __init__() method to initilaise front and rear reference variable and item_count to track number of elements
class Deque:
    def __init__(self):
        self.front=None
        self.rear=None
        self.item_count=0

    #define function is_empty to check if the deque is empty in Deque class
    def is_empty(self):
        return self.front==None
    #define insert_front() to add data at the front of the deque  
    def insert_front(self,data):
        n=Node(None,data,self.front)
        if self.is_empty():
            self.rear=n
        else:
            self.front.prev=n    
        self.front=n 
        self.item_count+=1   
    #define insert_rear() to add data at the rear end of the deque  
    def insert_rear(self,data):
        n=Node(self.rear,data,None)
        if self.is_empty():
            self.front=n
        else:
            self.rear.next=n    
        self.rear=n 
        self.item_count+=1   

    #define delete_front() to delete front element from the deque
    def delete_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        if self.front==self.rear:
            self.front=None
            self.rear=None
        else:
            self.front=self.front.next
            self.front.prev=None
        self.item_count-=1    
    #define delete_rear() to delete rear element from the deque
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        if self.front==self.rear:
            self.front=None
            self.rear=None
        else:
            self.rear=self.rear.prev
            self.rear.next=None
        self.item_count-=1 
    #define get_front() to return front element of the deque
    def get_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self.front.item
    #define get_rear() to return rear element of the deque
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self.rear.item   
    # define size() method to return size of the deque
    def size(self):
        return self.item_count

d1=Deque()
d1.insert_front(10)
d1.insert_front(20)
d1.insert_rear(30)
d1.insert_rear(40)
print(d1.get_front(),d1.get_rear())









            



#class deque to implement deque data structure using list. defining init method create an empty list as object as instance object member of deque
class Deque:
    def __init__(self):
        self.items=[]
    #defining is_empty to check if the deque is empty in deque class
    def is_empty(self):
        return len(self.items)==0 
    #define insert_front to add at the front end of the deque
    def insert_front(self,data):
        self.items.insert(0,data)
    #define insert_rear to add at the rear end of the deque
    def insert_rear(self,data):
        self.items.append(data)
    #define delete_front to remove front element from the deque
    def delete_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        else:
            self.items.pop(0)
    #define delete_rear to remove the rear element from the deque
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        else:
            self.items.pop()
    #define get_front to get the front element of the deque
    def get_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        else:
            return self.items[0]
    #define get_rear to get the front element of the deque
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        else:
            return self.items[-1] 
    #return the length
    def size(self):
        return len(self.items) 

q1=Deque()
q1.insert_front(10)
q1.insert_front(20)
q1.insert_rear(30)
q1.insert_rear(40)
print(q1.get_front(),q1.get_rear())


    



        

               
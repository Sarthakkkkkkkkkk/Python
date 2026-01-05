#class priority queue to implement priority queue using list.
class PriorityQueue:
    def __init__(self):
        self.items=[]
    #define push method in prority class queue to insert new data with given priority
    def push(self,data,priority):
        index=0
        while index<len(self.items) and self.items[index][1]<=priority:
            index+=1
        self.items.insert(index,(data,priority))
    def is_empty(self):
        return len(self.items)==0    
    #define pop methos in priority class queue which returns the highest priority data stored in priority queue data struture
    def pop(self):
        if self.is_empty():
            raise IndexError("priority queue is empty")
        return self.items.pop(0)[0]
    #size
    def size(self):
        return len(self.items)


p=PriorityQueue()
p.push("Amit",4)
p.push("Arjun",7) 
p.push("Ashima",2) 
p.push("Agrah",5) 
p.push("Anant",8) 
p.push("Ambika",1)

while not p.is_empty():
    print(p.pop())  



class Stack:
    def __init__(self):
        self.items=[]

    #define a method is_empty() to check if the stack is empty in stackclass
    def is_empty(self):
        return len(self.items)==0

    #define push method to add data on to the stack
    def push(self,data):
        self.items.append(data)

    #define pop method to remove top element from stack
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("Stack is Empty")

    #define peek method to return top element on the stack
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("Stack is Empty") 

    #define size method to return the size of the stack that is number of elements in stack
    def size(self):
        return len(self.items)

s1=Stack()
s1.push(10)
s1.push(20)
s1.push(30)
print("Top element is:",s1.peek()) 
print("Removed element is:",s1.pop())
print("Top element is:",s1.peek()) 
print()       
            

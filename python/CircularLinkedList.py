# #Defining a node
# class Node:
#     def __init__(self,item=None,next=None):
#         self.item=item
#         self.next=next
# #class CLL to implement SLL with init() method to create and initiliase last reference variable
# class CLL:
#     def __init__(self,last=None):
#         self.last=last

#     #method to check if the linked list is empty in CLL class
#     def is_empty(self):
#         return self.last==None

#    #defining a method insert_at_start() to insert an element at the starting of the list
#     def insert_at_start(self,data):

#     n=Node(data)
#      if self.is_empty():
#         n.next=n
#         self.last=n
#      else:
#         n.next=self.last.next
#         self.last.next=n    
#    #defining a method insert_at_last() to insert an element at the end of the list
#     def insert_at_last(self,data):
#     n=Node(data)
#      if self.is_empty():
#         n.next=n
#         self.last=n
#      else:
#         n.next=self.last.next
#         self.last.next=n
#         self.last=n    
#    #in class CLL define a method search() to find the node with specific element value
#     def search(self,data):
#      if self.is_empty():
#         return None
#     temp=self.last.next
#      while temp!=self.last:
#         if temp.item==data:
#             return temp
#         temp=temp.next
#     if temp.item==data:
#         return temp
#     else:
#         return None



#    #in class CLL define a method insert_after() to insert new node after the given node
#     def insert_after(self,temp,data):
#     if temp is not None:
#         n=Node(data,temp.next)
#         temp.next=n
#         if temp=self.last:
#             self.last=n
#    #function to print all the elements of list
#     def print_list(self):
#     if not self.is_empty():
#         temp=self.last.next
#         while temp!=self.last:
#            print(temp.item,end=' ')
#            temp=temp.next
#         print(temp.item)   
#    #defining the method delete_first() to delete first element from the list
#     def delete_first(self):
#     if not self.is_empty():
#         if self.last.next==self.last:
#             self.last=None
#         else:
#             self.last.next=self.last.next.next

#    #defining the method delete_last() to delete last element from the list
#     def delete_last(self):
#     if not self.is_empty():
#          if self.last.next==self.last:
#             self.last=None
#          else:
#             temp=self.last.next
#             while temp.next!=self.last:
#                 temp=temp.next
#             temp.next=self.last.next
#             self.last=temp
#     #defining the method delete_item() to delete specific element in the list
#     def delete_item(self,data):
#         if not self.is_empty():
#             if self.last.next==self.last:
#                 if self.last.item==data:
#                     self.last=None
#             else:
#                 if self.last.next==data:
#                     self.delete_first()
#                 else:    
#                     temp=self.last.next
#                     while temp!=self.last:
#                         if temp.next==self.last():
#                             if self.last.item==data:
#                               self.delete_last()
#                             break  
#                         if temp.next.item==data:
#                             temp.next=temp.next.next
#                             break
#                         temp=temp.next
#     def __iter__(self):
#         if self.last==None:
#             return CLLIterator(None)
#         else:
#             return CLLIterator(self.last.next)                        
# #Iterator
# class CLLIterator():
#     def __init__(self,start):
#         self.current=start
#         self.start=start
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current==None:
#             raise StopIteration
#         data=self.current.item
#         self.current=self.current.next
#         if self.current==self.start:
#             raise StopIteration

#         return data

# cll=CLL()
# cll.insert_at_start(10)
# cll.insert_at_start(20)
# cll.insert_at_last(30)
# cll.insert_at_last(40)
# cll.insert_after(cll.search(10),50)
# for x in cll:
#     print(x,end=' ')
# print()

class Node:
    def __init__(self,item=None,next=None):
        self.item=item
        self.next=next

class CLL:
    def __init__(self,last=None):
        self.last=last

    def is_empty(self):
        return self.last==None

    def insert_at_start(self,data):
        n = Node(data)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n    

    def insert_at_last(self,data):
        n = Node(data)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n
            self.last = n

    def search(self,data):
        if self.is_empty():
            return None
        temp = self.last.next
        while temp != self.last:
            if temp.item == data:
                return temp
            temp = temp.next
        if temp.item == data:
            return temp
        return None

    def insert_after(self,temp,data):
        if temp is not None:
            n = Node(data,temp.next)
            temp.next = n
            if temp == self.last:
                self.last = n

    def print_list(self):
        if not self.is_empty():
            temp = self.last.next
            while temp != self.last:
                print(temp.item,end=' ')
                temp = temp.next
            print(temp.item)

    def delete_first(self):
        if not self.is_empty():
            if self.last.next == self.last:
                self.last = None
            else:
                self.last.next = self.last.next.next

    def delete_last(self):
        if not self.is_empty():
            if self.last.next == self.last:
                self.last = None
            else:
                temp = self.last.next
                while temp.next != self.last:
                    temp = temp.next
                temp.next = self.last.next
                self.last = temp

    def delete_item(self,data):
        if not self.is_empty():
            if self.last.next == self.last:
                if self.last.item == data:
                    self.last = None
            else:
                if self.last.next.item == data:
                    self.delete_first()
                else:
                    temp = self.last.next
                    while temp != self.last:
                        if temp.next == self.last:
                            if self.last.item == data:
                                self.delete_last()
                            break
                        if temp.next.item == data:
                            temp.next = temp.next.next
                            break
                        temp = temp.next

    def __iter__(self):
        if self.last == None:
            return CLLIterator(None)
        else:
            return CLLIterator(self.last.next)

class CLLIterator():
    def __init__(self,start):
        self.current = start
        self.start = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current == None:
            raise StopIteration
        data = self.current.item
        self.current = self.current.next
        if self.current == self.start:
            raise StopIteration
        return data

cll=CLL()
cll.insert_at_start(10)
cll.insert_at_start(20)
cll.insert_at_last(30)
cll.insert_at_last(40)
cll.insert_after(cll.search(10),50)
for x in cll:
    print(x,end=' ')
print()
cll.print_list()
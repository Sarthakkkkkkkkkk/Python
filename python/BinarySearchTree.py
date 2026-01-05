# #defining class Node with instance variables left, item and right. left --> left child node, right -->right child node, item-->data item
# class Node:
#     def __init__(self,left=None,item=None,right=None):
#         self.left=left
#         self.item=item
#         self.right=right
# #class BST to implement Binary Search Tree. init to create root instance variable to hold the reference of the root node
# class BST:
#     def __init__(self):
#         self.root=None
#     #in class BST defining insert method to store new data item in Binary search tree
#     def insert(self,data):
#         self.root=self.rinsert(self.root,data)
#     def rinsert(self,root,data):
#         if root is None:
#             return Node(data)  
#         if data < root.item:
#             root.left=self.rinsert(root.left,data)
#         elif data > root.item:
#             root.right=self.rinsert(root.right,data)
#         return root
    
    
#     #in class BST, defining a search method to find a given item in a binary search tree and return the node reference.
#     def search(self,data):
#         return self.rsearch(self.root,data)
#     def research(self,root,data):
#         if root is None or root.item==data:
#             return root
#         if data<root.item:
#             return self.rsearch(root.left,data)
#         else:
#             return self.rsearch(root.right,data)
#     #In order traversal
#     def inorder(self):
#         result=[]
#         self.rinorder(self.root,result)
#         return result
#     def rinorder(self,root,result):
#         if root:
#             self.rinorder(root.left,result)
#             result.append(root.item)
#             self.rinorder(root.right,result)
#     #preorder
#     def preorder(self):
#         result=[]
#         self.rpreorder(self.root,result)
#         return result
#     def rpreorder(self,root,result):
#         if root:
#             result.append(root.item)
#             self.rpreorder(root.left,result)
#             self.rpreorder(root.right,result)
#     #postorder
#     def postorder(self):
#         result=[]
#         self.rpostorder(self.root,result)
#         return result
#     def rpostorder(self,root,result):
#         if root:
#             self.rpostorder(root.left,result)
#             self.rpostorder(root.right,result) 
#             result.append(root.item)  

#     # method to find the minimum value item node
#     def min_value(self,temp):
#         current=temp
#         while current.left is not None:
#             current=current.left
#         return current.item    
#     # method to find the minimum value item node
#     def max_value(self,temp):
#         current=temp
#         while current.right is not None:
#             current=current.right
#         return current.item
#     #define a method to delete a node from binary search tree
#     def delete(self,data): 
#         self.root=self.rdelete(self.root,data)
#     def rdelete(self,root,data):
#         if root is None:
#             return root
#         if data < root.item:
#             root.left=self.rdelete(root.left,data)
#         elif data > root.item:
#             root.right=self.rdelete(root.right,data)  
#         else:
#             if root.left is None:
#                 return root.right
#             elif root.right is None:
#                 return root.left  
#             root.item=self.min_value(root.right)
#             self.rdelete(root.right,root.item)
#         return root
#     #size method to return the number of elements present in BST
#     def size(self):
#         return len(self.inorder())
            




             


           
           
# b=BST()
# b.insert(30)
# b.insert(20)
# b.insert(10)
# b.insert(50)
# b.insert(40)
# print(b.inorder())
# print(b.min_value(b.root))
# print(b.max_value(b.root))
# b.delete(30)
# print(b.inorder())
# print(b.size())

#defining class Node with instance variables left, item and right. left --> left child node, right -->right child node, item-->data item
class Node:
    def __init__(self,left=None,item=None,right=None):
        self.left=left
        self.item=item
        self.right=right

#class BST to implement Binary Search Tree. init to create root instance variable to hold the reference of the root node
class BST:
    def __init__(self):
        self.root=None

    #in class BST defining insert method to store new data item in Binary search tree
    def insert(self,data):
        self.root=self.rinsert(self.root,data)

    def rinsert(self,root,data):
        if root is None:
            return Node(None, data, None)  
        if data < root.item:
            root.left=self.rinsert(root.left,data)
        elif data > root.item:
            root.right=self.rinsert(root.right,data)
        return root
    
    #in class BST, defining a search method to find a given item in a binary search tree and return the node reference.
    def search(self,data):
        return self.rsearch(self.root,data)

    def rsearch(self,root,data):
        if root is None or root.item==data:
            return root
        if data<root.item:
            return self.rsearch(root.left,data)
        else:
            return self.rsearch(root.right,data)

    #In order traversal
    def inorder(self):
        result=[]
        self.rinorder(self.root,result)
        return result

    def rinorder(self,root,result):
        if root:
            self.rinorder(root.left,result)
            result.append(root.item)
            self.rinorder(root.right,result)

    #preorder
    def preorder(self):
        result=[]
        self.rpreorder(self.root,result)
        return result

    def rpreorder(self,root,result):
        if root:
            result.append(root.item)
            self.rpreorder(root.left,result)
            self.rpreorder(root.right,result)

    #postorder
    def postorder(self):
        result=[]
        self.rpostorder(self.root,result)
        return result

    def rpostorder(self,root,result):
        if root:
            self.rpostorder(root.left,result)
            self.rpostorder(root.right,result) 
            result.append(root.item)  

    # method to find the minimum value item node
    def min_value(self,temp):
        current=temp
        while current.left is not None:
            current=current.left
        return current.item    

    # method to find the minimum value item node
    def max_value(self,temp):
        current=temp
        while current.right is not None:
            current=current.right
        return current.item

    #define a method to delete a node from binary search tree
    def delete(self,data): 
        self.root=self.rdelete(self.root,data)

    def rdelete(self,root,data):
        if root is None:
            return root
        if data < root.item:
            root.left=self.rdelete(root.left,data)
        elif data > root.item:
            root.right=self.rdelete(root.right,data)  
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left  
            root.item=self.min_value(root.right)
            root.right=self.rdelete(root.right,root.item)
        return root

    #size method to return the number of elements present in BST
    def size(self):
        return len(self.inorder())
             


b=BST()
b.insert(30)
b.insert(20)
b.insert(10)
b.insert(50)
b.insert(40)

print(b.inorder())
print(b.min_value(b.root))
print(b.max_value(b.root))

b.delete(30)
print(b.inorder())
print(b.size())


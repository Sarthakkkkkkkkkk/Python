# class student:
#     college="Pulchowk Campus"
#     def __init__(self,full_name,marks): #constructors
#         print("Adding new students in a class")
#         self.name=full_name
#         self.marks=marks

# s1=student("karan",98)
# print(s1.name,s1.marks) 
# print(s1.college) 

# s2=student("Sarthak",99)
# print(s2.name,s2.marks)
# print(s2.college)


#Methods
# class student:
#     college="Pulchowk Campus"
#     def __init__(self,full_name,marks,faculty): #constructors
#         print("Adding new students in a class")
#         self.name=full_name
#         self.marks=marks
#         self.faculty=faculty
#     def welcome(self):
#         print("welcome student",self.name)  
#     # def faculty(self):
#     #     return self.faculty     

# s1=student("karan",98,"Electronics")
# print(s1.name,s1.marks) 
# print(s1.college) 
# s1.welcome()
# # print(s1.faculty())

#Parctice Create student class that takes name & marks of 3 subjects as arguments in constructor.
#Then create a method to print the average.


# class student:

#     def __init__(self,name,marks1,marks2,marks3):
#         self.name=name
#         self.marks1=marks1
#         self.marks2=marks2
#         self.marks3=marks3
#     def average(self):
#         return (self.marks1+self.marks2+self.marks3)/3
# s1=student("Sathak",90,90,100)
# print(s1.name,s1.marks1,s1.marks2,s1.marks3)
# print(s1.average())        


#Static methods refer notes

#Abstraction and Encapsulation
# class car:
#     def __init__(self):
#         self.acc=False
#         self.brk=False
#         self.clutch=False
#     def start(self):
#         self.acc=True
#         self.clutch=True
#         print("car started...")
# c1=car()
# c1.start()            


# Create Account class with 2 attributes - balance & account no.
# Create methods for debit, credit & printing the balance.
class Account:

    def __init__(self,balance,account_no):
        self.balance=balance
        self.account_no=account_no

    def debit(self,amount):
        self.balance-=amount
        print("Rs.",amount,"was debited")
        print("total balace is:",self.printing())

    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited")
        print("total balance is:",self.printing())

    def printing(self):
        return self.balance        




acc1=Account(10000,123456)   
print(acc1.balance)
print(acc1.account_no)  
acc1.debit(1000)
acc1.credit(1000)
# print(acc1.printing())       
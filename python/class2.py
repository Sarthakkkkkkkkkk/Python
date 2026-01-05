#private attributes and methods
#just __ garnaley private huncha
# class Account:
#     def __init__(self,acc_no,acc_pw):
#         self.acc_no=acc_no
#         self.__acc_pw=acc_pw
#     def reset_pw(self):
#         print(self.__acc_pw)    #class bhitra access garna milcha

# a1=Account(12345,"abcd")
# print(a1.acc_no)
# # print(a1.acc_pw)  class bahira access garna mildaina
# print(a1.reset_pw())        


# Inheritance
#single level
# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car started...")

#     @staticmethod
#     def stop():
#         print("car stopped...")

# class ToyotaCar(Car):
#     def __init__(self,name):
#         self.name=name

# car1=ToyotaCar("fortuner")
# print(car1.name)
# print(car1.start())
# print(car1.color)

#multilevel
# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car started...")

#     @staticmethod
#     def stop():
#         print("car stopped...")

# class ToyotaCar(Car):
#     def __init__(self,brand):
#         self.brand=brand

# class Fortuner(ToyotaCar):
#     def __init__(self,type):
#         self.type=type


# car1=Fortuner("Diesel")
# car1.start()

#multiple
# class A:
#     var1="welcome to class A"

# class B:
#     var2="welcome to class B" 

# class C(A,B):
#     var3="welcome to class C"

# c1=C()
# print(c1.var1)
# print(c1.var2)
# print(c1.var3)           

#CLASS METHOD
# class Person:
#     name="anonymous"

#     # def changeName(self,name):
#     #     self.__class__.name=name

#     @classmethod
#     def changeName(cls,name):
#         cls.name=name
        

# p1=Person()
# p1.changeName("rahul")
# print(p1.name)  
# print(Person.name)    
# 

#Property decorator
# class Student:

#     def __init__(self,phy,chem,eco):
#         self.phy=phy
#         self.chem=chem
#         self.eco=eco

#     @property
#     def percentage(self):
#         return str((self.phy+self.chem+self.eco)/3)+"%"


# s1=Student(98,97,96)
# print(s1.percentage)
# s1.phy=86
# print(s1.percentage)        


 #Polymorphism
# class Complex:

#     def __init__(self,real,imag):
#         self.real=real
#         self.imag=imag 

#     def show(self):
#         print(self.real,"+",self.imag,"j")

#     def __add__(self,c2):
#         newReal=self.real+c2.real
#         newImag=self.imag+c2.imag
#         return Complex(newReal,newImag) 
    
#     def __sub__(self,c2):
#         newReal=self.real-c2.real
#         newImag=self.imag-c2.imag
#         return Complex(newReal,newImag)       

# c1=Complex(2,3)
# c1.show()
# c2=Complex(1,2)
# c2.show()    
# # c3=c1.add(c2)
# c3=c1+c2
# print(c3.show())  
# c3=c1-c2
# print(c3.show())      


#Practice
class Employee:

    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary

    def showdetails(self):
        print("role=",self.role)
        print("dept=",self.dept)
        print("salary=",self.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","IT",100000)


eng1=Engineer("Rahul",25)
eng1.showdetails()          
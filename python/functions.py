#average of three numbers

# def print_average(a,b,c):
#     return (a+b+c)/3

# avg=float(print_average(2.0,4.0,6.0))
# print(avg)    

#printing the length of the list
# def print_length_of_list(list=[1,2,3,4]):
#     return len(list)

# print(print_length_of_list())   

#printing list on the single line
# def print_length_of_list(list=[1,2,3,4]):
#     return list

# print(print_length_of_list())

#Factorial of n
# def fact(n):
#     f=1
#     i=1
#     while i<=n:
#         f=f*i
#         i+=1
#     return f

# print(fact(5))        


#converting USD to NPR

# def conversion(dollar):
#     NPR=dollar*130
#     return NPR

# print(conversion(5))   

#  n=int(input("Enter the number n:"))
# def req_func(n):
   
#     if(n%2==0):
#         print("even")
#     else:
#         print("Odd") 

# req_func(n)            

#Recursion

# def fun_fact(n):
#     if (n==1 or n==0):
#         return 1
#     else:    
#         return n* fun_fact(n-1)

# print(fun_fact(5))

#sum of n natural numbers
# def natural(n):
#     if (n==0):
#         return 0
       
#     return natural(n-1)+n
# print(natural(5))

#Recursive function to print all the elements in a list
def print_list(list,indx=0):
    if(indx==len(list)):
        return 
    print(list[indx])
    print_list(list,indx+1)

fruits=["apple","mango","banana"]
print_list(fruits)       


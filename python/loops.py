# count=1
# while count<=5:
#     print("Sarthak")
#     count+=1

#printing numbers from 1 to 100
# i=1
# while i<=100:
#     print(i)
#     i+=1

#Multiplication table of number n
# n=int(input("Enter the n which table you want to print:"))
# i=1
# while i<=10:
#     print(n*i)
#     i+=1

#Printing the elements of following list using loop
# list=[1,4,9,6,25,36,49,64]
# i=0
# while i<len(list):
#     print(list[i])
#     i+=1

#Search the number x in the tuple
# tup=(1,4,9,6,25,36,49,64)
# x=36
# i=0
# while i<len(tup):
#     if (tup[i]==x):
#         print("Found",i)


#     i+=1

#break and continue
# i=1
# while i<=10:
#     if(i==3):
#         i+=1
#         continue
#     print(i)
#     i+=1

# i=1
# while i<=10:
#     if(i==3):
#         i+=1
#         break
#     print(i)
#     i+=1    

#For loops and list,tuple.. traversals
# fruits=["apple","mango","banana","grapes"]
# for val in fruits:
#     print(val)

# tup=(1, 4, 9, 16, 25, 36, 49, 64, 81,100)
# x=36
# for val in tup:
#     if(val==x):
#         print("Found",val)
        

 #sum of n natural numbers using while loop
 n=5
 sum=0
 i=1
 while i<=n:
    sum=sum+i
    i+=1
print("Sum is:",sum)      
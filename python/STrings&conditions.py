# #indexing
# str="Sarthak Bhattarai"
# print(str[2])

# Slicing
# str="Sarthak Bhattarai"
# print(str[1:4])
 

# Negative slicing +indexing
# Apple--->> e(-1), l(-2), p(-3), p(-2), A(-1)

# str="Apple"
# print(str[-3:-1])

#program to enter user's first name and calculate the length

# name=input("Enter first name:")
# print(name)
# print(len(name))

#occuramce of $ in string
# str="$$$$a"
# print(str.count("$"))

#Conditions

a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))

if(a>b and a>c):
    print("a is agreater number")
elif(b>a and b>c):
    print("b is agreater number")
else:
    print("c is agreater number")        
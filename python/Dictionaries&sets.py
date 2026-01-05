# info ={
#     # "Key":"Value"
#     "Name":"Sarthak",
#     "SUbjects":["Antenna","AI","Embedded Systems"],
#     "Age":"21",
#     "Subject":"BEI"


# }
# print(info)
# print(info["Name"]) #individually ni print garna milcha
# info["SurName"]="Bhattarai" #mutable
# print(info)

# #Nested dictionaries
# profile={
#     "Name":"Sarthak Bhattarai",
#     "marks":{
#         "Engineering Mathematics III":"57",
#         "Microprocessor":"58",
#     }

# }
# print(profile)
# print(profile["marks"]["Microprocessor"])

#Sets
# collection={1,2,3,4}
# print(collection)
# print(type(collection))

# # name=set() #empty set create garney tarika
# # dict={} #empty dictionary create garney tarika
#  #set is mutable but the elements of the sets are immutable

#practice
# dict ={
#   "table": ["a piece of furnitures", "list of facts & figures"],
#   "cat":"a small animal",
# }
# print(dict)

# dict={}
# x=int(input("Enter marks in physics"))
# dict.update({"Physics":x})
# x=int(input("Enter marks in chemistry"))
# dict.update({"Chemistry":x})
# x=int(input("Enter marks in economics"))
# dict.update({"Economics":x})

# print(dict)

#storing 9 and 9.0 in a set
value={9,"9.0"}
print(value)

val={9,9,25,8,8.0} #8 ra 8.0 yekchoti matra print huncha in set so string banauna parcha if diffent ho bhaney
print(val)
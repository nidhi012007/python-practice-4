# info = {
#     "key" : "value",
#     "subject": ["maths","python","java"],
#     "name" : "nidhi", #creating dic
#     "age" : 19
#     }


# print( info["name"])
# print( info["subject"])
# print( info["age"])


# null_dict = {}
# null_dict["name"] = "nidhi" #null dict
# print(null_dict)

# student = {
#     "name" : "nidhi shinde",
#     "subject" : {
#         "phy" : 97,
#         "maths" : 85,  #nested dict
#         "chem" : 75
#     }
# }
# print(student["subject"]["chem"])


# student = {
#      "name" : "nidhi shinde",
#      "subject" : {
#          "phy" : 97,
#         "maths" : 85,  #nested dict
#          "chem" : 75
#      }
#  }
# print(len(list(student.keys())))  # myDict.keys()


# student = {
#      "name" : "nidhi shinde",
#      "subject" : {
#          "phy" : 97,
#         "maths" : 85,  #nested dict
#          "chem" : 75
#      }
#  }
# print(list(student.values())) #myDict.values()

# student = {
#      "name" : "nidhi shinde",
#      "subject" : {
#          "phy" : 97,
#         "maths" : 85,  #myDict.item()
#          "chem" : 75
#      }
#  }
# print = list(student.items())

# student = {
#      "name" : "nidhi shinde",
#      "subject" : {
#          "phy" : 97, #myDict.key()
#         "maths" : 85,  
#          "chem" : 75
#      }
#  }

# # print(student["name"])
# # print(student.get("name"))
# #OR
# # print(student["name2"]) # error
# print(student.get("name2")) # no error -> None

# student = {
#      "name" : "nidhi shinde",
#       "subject" : {
#           "phy" : 97,
#          "maths" : 85,  # myDict.update
#          "chem" : 75
#       }
#   }
# student.update({"city": "mumbai","age": 19})
# print(studeent)



#collection creating sets
# collection = {1,2,2,3,4, "hello" , "world"}
# print((collection))
# print(len(collection))

# collection = set() # empty set: syntax
# print(type(collection))

# collection = set()
# collection.add(1)
# collection.add(2)  #set.Add()
# collection.add(3)
# # print(collection)

# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add(3) # set.remove()

# collection.remove(2)
# print(collection)

# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add(3)

# collection.clear() # set.celar()
# print(collection)

# collection = {"hello", "nidhi shinde" ,"world", "coding","python"}
# print(collection.pop()) # set.pop()
# print(collection.pop()) 


# set1 = {1,2,3}
# set2 = {2,3,4}

# print(set1.union(set2)) #{1,2,3,4}  #union
# print (set1)
# print(set2)

# set1 = { 1,2,3}
# set2 = {2,3,4} # intersection

# print(set1.intersection(set2)) #{2,3}

#  #program
# dictionary = {
#     "key" : "value",
#     "table" : "a piece of furniture", "list of facts and figures"
#      "cat" : "a small animal"
# }
# print(dictionary)

# subject = {
#     "python","java","C+","javascript","java",
#     "python","java","c++","c"
# }
# print(subject)

# marks=set()

# x = int(input("enter phy :"))
# marks.update({"phy" : x})

# x = int(input("enter maths :"))
# marks.update({"maths" : x})

# x = int(input("enter chm:"))
# marks.update({"chm " : x})

# print(marks)

# values = {9 , "9.0"} 
# print(values) # if u want to store 9 and 9.0 so they give onli 9 as a output so 9.0 can store in string like "9.0"

values = {
    ("float",9.0),
    ("int" , 9)
}
print(values)


# d = {"a":1, "b":4, "c":6}
# d["b"]=7  #update
# d["e"]=9 # create
# del d["a"] #del
# print(d)

# dict traversing
# d = {10:20, 30:100, 40:200, 50:300}
# # for i in d: #by default it opt keys
# #     # print(i) #direct accessing the keys
# #     print(d[i])  #aceessing the key values

# for i in d.values(): #direct acessing the key values
#     print(i)
# d.clear() #to cear all values


# help(dict)   # to see dictionary functions 

# shallow copy deep copy 
# b = {"a":23, "c":45, "d":90, "e":56}
# a = b
# a["c"]=40 #this is deep copy
# print(b)

# shallow copy

# dic_1 = {"name":"atika", "age":20, "subject":"computerScience"}
# dic_2 = dic_1.copy()
# dic_2["subject"] = "AI"
# print(dic_1) #dic_1 remain same due to shallow copy
# print(dic_2) #dic_2 change 


# student = {
#     "name": "Atika",
#     "age": 20,
#     "course": "BSCS"
# }

# # 1. keys()
# # Returns all keys of the dictionary
# print("Keys:", student.keys())

# # 2. values()
# # Returns all values of the dictionary
# print("Values:", student.values())

# # 3. items()
# # Returns all key-value pairs as tuples
# print("Items:", student.items())

# # 4. get()
# # Returns the value of a specified key
# print("Get:", student.get("name"))

# # 5. update()
# # Adds new key-value pairs or updates existing values
# student.update({"age": 21, "city": "Lahore"})
# print("Update:", student)

# # 6. pop()
# # Removes a specified key and returns its value
# student.pop("age")
# print("Pop:", student)

# # 7. popitem()
# # Removes and returns the last inserted key-value pair
# student.popitem()
# print("Popitem:", student)

# # 8. copy()
# # Creates a shallow copy of the dictionary
# new_student = student.copy()
# print("Copy:", new_student)

# # 9. setdefault()
# # Returns the value if the key exists.
# # Otherwise, inserts the key with a default value.
# student.setdefault("marks", 90)
# print("Setdefault:", student)

# # 10. fromkeys()
# # Creates a new dictionary using given keys and a common value
# keys = ["a", "b", "c"]
# new_dict = dict.fromkeys(keys, 0)
# print("Fromkeys:", new_dict)

# # 11. clear()
# # Removes all elements from the dictionary
# student.clear()
# print("Clear:", student)






# # sets are also data structures but you cannot have any dublicates value 
# # semi hetrogenous means int, strings,tuples you can add
# # Set is mutable: You can modify its elements.
# # Set elements are immutable: You cannot store mutable elements like lists or dictionaries inside a set.
# # Sets are unordered and do not allow duplicates.

# # x ={} #its not a set its an empty dictionary
# # x = {1,2,3,"hello",67} #immutable objects are hash values hash means values store randomly thriugh hash
# # for i in x:
# #     print(hash(i))


# x = frozenset({1,2,3,45,67}) 
# print(hash(x))

# # # set methods
# x = {1,2,3,"hello",67}
# print(x.pop())
# print(x.add(5))
# # clear claers all values
# print(x)


# # union
# a = {1,2,3,4,5,6}
# b ={4,7,8,9,10}
# s = a.union(b)  #we also use a|b gives the same result
# print(s)

# # intersection
# a = {1,2,3,4,5,6}
# b ={4,2,5,9,10}
# s = a.intersection(b) #a&b
# print(s)


# #  difference
# a = {1,2,3,4,5,6}
# b ={4,7,8,9,10}
# s =a.difference(b) # a-b
# print(s)

# # symmetric operation
# a = {1,2,3,4,5,6}
# b ={4,2,5,9,10}
# s = a.symmetric_difference(b) #a^b
# print(s)


# inrersetion 
help(dict)


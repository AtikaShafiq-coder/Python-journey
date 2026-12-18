# lists are mutable datastructures in python.
# (means changable) you can insert, delete, update the elements of list.
#  They are used to store multiple items in a single variable. 
# Lists are created using square brackets [] and can contain elements 
# of different data types, including other lists.

list = [3,4,5,8,9,[5,7,6],"string", 3.5, True]
print(list[::-1])


# traversing a list
list = [3,4,5,8,9,[5,7,6],"string", 3.5, True]
for i in range(len(list)):
    print(list[i])

# another way to direct traversing
list = [3,4,5,8,9,[5,7,6],"string", 3.5, True]
for i in list:
    print(i)


#  function() method (form inside the class)
# # for checking functions of list
# print(dir(list)) 

# append function 
l1 = [1,2 ,4 ,5 ,6] # add element at the end
l1.append(8)
print(l1)

# insert function
l2 = [4,5,6,78,9,2] # add element at particular index
l2.insert(0,1)
print(l2)

# extend function
l3 = [20,34,56,78] # add multiple elements at the end
l3.extend([58,77,88,99,90])
print(l3)

#  meet different list functions 
numbers = [5, 2, 9, 1, 5, 6]
numbers.append(10)          # Adds 10 to the end
numbers.insert(2, 15)       # Inserts 15 at index 2
numbers.extend([20, 25, 30]) # Adds multiple elements at the end
numbers.remove(5)           # Removes the first occurrence of 5

popped_item = numbers.pop(3) # Removes and stores element at index 3
index = numbers.index(6)     # Finds the index of 6
count_5 = numbers.count(5)   # Counts occurrences of 5

numbers.sort()               # Sorts in ascending order
numbers.reverse()            # Reverses the list order

new_numbers = numbers.copy()  # Creates a copy of the list
numbers.clear()               # Removes all elements


# mutability of list
list = [23,4,5,6,7]
list[0] = 3
print(list)










# print only positive and negative elements in list
list_3 = [2,3,4,-4,-6,-8]
for i in list_3:
    if i>0:
        print(i)

print("negative elements are: ")
for i in list_3:
    if i<0:
        print(i)

#  find the mean of list elements
l1 = [4,45,67,88,23,34]
sum = 0
for i in l1:
    sum+=i

mean = sum/len(l1)
print(mean)

# find the largest number and at index too
l1 = [4, 45, 67, 88, 23, 34]
largest = l1[0]
index = 0
for i in range(len(l1)):
    if l1[i]>largest:
        largest = l1[i]
        index = i

print(largest)


# finf second_largest number in list
l = [23,45,67,78,88,90,100]
largest = l[0]
sec_largest = l[0]
largest_index = 0
sec_largest_index = 0
for i in range(len(l)):
    if l[i]>largest:
        sec_largest=largest
        sec_largest_index = largest_index

        largest = l[i]
        largest_index = i
    elif l[i]>sec_largest:
        sec_largest = l[i]
        sec_largest = i

print(f"largest {largest} at {largest_index} and secondlargest {sec_largest} at {sec_largest_index}")

# check the list is sorted if not then sort the list
list1 =[56,34,23,11,78,22]
sorted_list = sorted(list1)
for i in list1:
    if list1 == sorted_list:
        print("list is sorted")

print(sorted_list)

# check the list is sorted or not
a =[56,34,23,11,78,22]
for i in range(len(a)-1):
    if a[i]<a[i+1]:
        continue
    else:
        print("notsorted")
        break

else:
    print("sorted")




#  find the secondgreatest element and print its index too
l1 = [4, 45, 67, 88, 23, 34]

largest = l1[0]
second_largest = l1[0]

for i in l1:
    if i>largest:
        second_largest = largest
        largest = i
    elif i>second_largest:
        second_largest = i

print("largest",largest,"second_largest",second_largest)

# find minimum number in the list
l2 = [34,56,78,2,9]
min = l2[0]
for i in l2:
    if i<min:
        min = i

print("minimum", min)

#  count even and odd numbers in list
l2 = [34,56,78,22,9,45,44,24]
count_even = 0
count_odd = 0
for i in l2:
    if i%2==0:
        count_even+=1
    else:
        count_odd+=1

print(f"even numbers: {count_even} oddnumbers {count_odd}")

# remove dublicates from list

l2 = [56,88,66,54,33,22,22,22,56]
remove_dup = set(l2)
print(remove_dup)

# count he frequency of list

l2 = [56,88,66,66,33,22,22,22,56]
num =int(input("Enter the number: "))
count = 0
for i in l2:
    if i == num:
        count+=1

print(count)

# to concatinate lists withoooooout + operation 
l1 = [4, 45, 67, 88, 23, 34]
l2 = [34,56,78,22,9,45,44,24]
l1.extend(l2) 
print(l1)


# concatinate with the help pgf append function 
l1 = [4, 45, 67, 88, 23, 34]
l2 = [34,56,78,22,9,45,44,24]
for i in l2:
    l1.append(i)  #one by one added element in list

print(l1)

# second smallest number 
l2 = [34,56,78,2,9]
min = l2[0]
sec_min = l2[0]
for i in l2:
    if i<min:
        sec_min = min
        min = i
    elif i<sec_min:
        sec_min = i

print("minimum", min, "sec_min",sec_min)




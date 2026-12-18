#merge two python dictioneries

# dic_1 = {10:100,20:200,30:300}
# dic_2 = {40:400,50:500,60:600}
# for i in dic_2:
#     dic_1[i]=dic_2[i]

# print(dic_1)

# if keys are same then its update te value
# dic_1 = {10:100,20:200,40:300}
# dic_2 = {40:400,50:500,60:600}
# for i in dic_2:
#     dic_1[i]=dic_2[i]

# print(dic_1)

# print the sum of all values in dictionary
# dic_1 = {10:100,20:200,40:300}
# sum = 0
# for i in dic_1:
#     sum = sum + dic_1[i]

# print("sum: ", sum)

# count the frequency of every number in list
# l = [10,10,10,10,100,100,100,20,20,200,200,200,200,200,40,300]
# d = {}
# for i in l:
#     if i in d.keys():
#         d[i]+=1
#     else:
#         d[i]=1

# print(d)

# concatenate but same key values are not updated 
dic_1 = {10:100,20:200,40:300}
dic_2 = {40:400,50:500,60:600}
for i in dic_2:
    if i in dic_1.keys():
        dic_1[i]+=dic_2[i]
    else:
        dic_1[i]=dic_2[i]
    

print(dic_1)

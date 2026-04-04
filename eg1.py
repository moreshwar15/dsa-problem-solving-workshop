# ip = [-1,2,-3,4,5,-6]
# op = []
# for i in ip:
#     if i < 0:
#         op.append(-i)
#     else:
#         op.append(-i)
# print(op)


# mydict = {
#     101: "moreshwar",
#     102: "uttam",
#     "103": "vishram",
#     "104": "daya",
#     101: "pundalik",
#     104: "raja"
# }
# print(mydict)

#with the help of key we have to print values
# a = mydict[102]
# print(a)


# # we will replace old value by new value
# mydict[102]="sanjiv"
# print(mydict)

# only print key x=0,1
# for x in mydict:
#     print(x)


# printing key and values both
# for x, t in mydict.items():
#   print(x, y)

# if i have to ad new key and value pair in my dictionary
# mydict["mobile_no"]= 4646463738
# print(mydict)


# a = {(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])

# a = {'a':1,'b':2,'c':3}
# print (a['a','b'])


# arr = {}
# arr[1] = 1
# arr['1'] = 2
# arr[1] += 1
# print(arr)
# sum = 0
# for k in arr:
#     sum += arr[k]
# print(sum)


# my_dist = {}
# my_dist[1] = 1
# my_dist['1'] = 2
# my_dist[1.0] = 4
# sum = 0
# for k in my_dist:
#     sum += my_dist[k]
# print(sum)


# mydict = {}
# mydict[(1,2,4)]=8
# mydict[(4,2,1)]=10
# mydict[(1,2)]=12
# sum=0
# for k in mydict:
#     sum +=mydict[k]
# print(sum)
# print(mydict)


# box = {}
# jars = {}
# crates = {}
# box['biscuit'] = 1
# box['cake'] = 3
# jars['jam'] = 4
# crates['box'] = box
# crates['jars'] = jars
# print(len(crates[box]))

dict = {'c':97, 'a':96, 'b':98}
for _ in sorted(dict):
    print(dict[_])
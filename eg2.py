# rec = {"Name" : "Python", "Age":"20"}
# r = rec.copy()
# print(id(r) == id(rec))


# rec = {"Name" : "Pthon", "Age":"20", "Addr" : "N3", "Country" : "USA"}
# id1 = id(rec)
# del rec
# rec = {"Name" : "Python", "Age":"20", "Addr" : "N3", "Country" : "USA"}
# id2 = id(rec)
# print(id1 == id2)


# ip = {"x":20,"y":10,"z":30}

# op = min(ip,key=ip.get)
# print(op)

# for i in range(1,4):
#     for j in range(1,4):
#         print(i, end=" ")
#     print()


# n = int(input("enter the number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()

# n = int(input("enter the number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(chr(64+i), end=" ")
#     print()

# n=int(input("Enter the number of rows: "))#5
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print("*",end=" ")
#     print()

# n = int(input("enter the number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(64+j), end=" ")
#     print()

# import time
# n=int(input("Enter the number of rows: "))#5
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         time.sleep(2)
#         print(n+1-i,end="")
#     print()

# import time
# n = int(input("enter the number of rows: "))
# for i in range(1,n+1): 
#     print(" "*(n-i),end=" ")          #n+1=6 
#     for j in range(1,i+1):
#         time.sleep(2)
#         print("*", end=" ")     
#     print()


# def msg():
#     print("Hello World")

# msg()
# msg()


def arithmatic():
    a = int(input("enter the first number: "))
    b = int(input("enter the second number: "))
    add = a+b
    sub = a-b
    mul = a*b
    div = a/b
    return add,sub,mul,div

print(arithmatic()) #calling function
result = arithmatic()
print("Arithmatic =",result)


#How many types of argument we can pass in function
# 1. positional argument
# 2. keyword argument
# 3. default argument
# 4. variable number of argument

#positional argument
# def login():
#     pass

# username = input("Enter username :")
# password = input("Enter password")
# login(username, password)


# positional argument
# def login(username, password):
#     if username == password:
#         print("Login successfully")
#     else:
#         print("Invalid creditial")
# username = input("Enter Username : ")
# password = input("Enter password : ")
# login(username,password)

#keyword argument
# def login(username, password):
#     if username == password:
#         print("Login successfully")
#     else:
#         print("Invalid creditial")

# login(username="admin", password="admin")# calling function


#default argument
# def cityName(city):
#     print(city)

# cityName("Delhi")
# cityName("Nagpur")
# cityName()


# variable length argument/ variable number of arguments

def nameofCity(*city):
    print("City Name's",city)

nameofCity("Goa", "Nagpur", "Mumbai", "Pune", "Nashik")
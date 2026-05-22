# print("hello world") # string 
# print(100) # integer 
# print(3.14) # float

# 02 data types  

# name = "alice" 
# print(name, type(name)) 
# age = 40
# print(age, type(age))
# marks = 85.5
# ismale = False 
# lst = [1,2,3]
# print(marks, type(lst))
# tup = (1,2,3)
# print(tup, type(tup))
# dct = {"name":"alice", "age":40}
# print(dct, type(dct))
# set1 = {1,2,3,3}
# print(set1, type(set1))

# 03 variables legal and illegal names:

firstname = "alice" # simple case
FirstName = "alice" # pascal case 
firstName = "alice" # camel case 
first_name = "alice" # snake case 
name1 = "alice" # number case 

# 04 input output: type casting : implicit and explicit age = int("89") 
# age = int(input("enter your age: "))  # explicit type casting
# print("hello", age , type(age) ) 

# number = 10 + 10.5
# print(number, type(number)) # implicit type casting

# 05 type conversion: type casting:  type constructor:

# age = int("89")
# print(age, type(age)) 

# # age = float("89.88")
# # print(age, type(age))

# isfullname = bool("67")
# print(isfullname, type(isfullname)) 

# tup = (1,2,3)
# lst = list(tup)
# print(lst, type(lst))

# tup2 = tuple([1,2,3])
# print(tup2, type(tup2))

# 06 list 

lst = []
lst.append(1)
lst.append(2)
lst.append("hello world")
lst.append(3.14)
lst.insert(1, "alice")

# lst2 = [1,2,3]
# lst.extend(lst2)
# lst.extend(["atif","ayesha","anam"])

# lst.pop(0)
# lst.remove("alice") 

# lst.clear() 

# del lst 

# print(lst)

# 07 loops  for loop , while loop;

# for z in range(1,500,5):
#     print(z)

# i = 0 
# while i < 500:
#     print(i)
#     i += 5

# 08 loops + list 

# list = [1,2,3,4,5] find 5 numbers in list

# lst = [1,2,3,4,5]
 
# for i in lst:
#     print(i)
#     if i == 6:
#         print("number is available")
#     else:
#         print("number is not available")

# class1 = ["asma","ayesha","anam","atif"]

# for name in class1:
#     if name == "ayesha":
#         print("name is available")
# else:
#     print("name is not available")

class1 = ["asma","ayesha","anam","atif"]
isnamehere = False

for name in class1:
    if name == "amna":
        isnamehere = True
        break

if isnamehere == True:
    print("name is available")
else:    
    print("name is not available")




































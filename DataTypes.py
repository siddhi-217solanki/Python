# Data Types 

# Immutable datatype
# 1. String
name = "Siddhi"
print(name)
print(type(name))

# 2. Interger
num1 = 21
print(num1)
print(type(num1))

# 3. Float
num2 = 1.2
print(num2)
print(type(num2))

# 4. Boolean
bool1 = True
print(bool1)
print(type(bool1))

# 5. Tuple
tup1 = (1,2,"hi",(1.1,1.2))
print(tup1)
print(type(tup1))

# 6.Complex
comp1 = 1 + 2j
print(comp1)
print(type(comp1))

# Mutable datatype
# 7. List
list1 = [1,2,"hi",[1.1,1.2]]
print(list1)
print(type(list1))

# 8. Dictionary
dict1 = {"name" : "siddhi", "age" : 22, "course" : "DS/DA", "isActive" : True}
print(dict1)
print(type(dict1))

# 9. Set
set1 = {1,2,3,4}
print(set1)
print(type(set1))

#Indexing on Data Types
# String
str1 = "Python"
print(str1)
print(str1[0])
print(str1[1])
print(str1[2])
print(str1[3])
print(str1[4])
print(str1[5])

# List
l1 = [2,4,6,8]
print(l1)
print(l1[2])


# Nested list
l2 = [1,2,3, [22,33,44], 4]
print(l2)
print(l2[3][1])   # [3] - gets the nested list and [1] - indexing inside the nested list.

# Tuple
t1 = (10, 20, "hello", 30)
print(t1)
print(t1[2])

# Dictionary
D1 = {"name" : "siddhi", "age" : 22}
print(D1)
print(D1["age"])   # to print the required output write the specified key(Dictonary = key : value pair)

# Nested Dictionary
d2 = {
    "name" : "nidhi",
    "age" : 27,
    "fruit" : ["banana", "kiwi"],
    "activities" : {
        "location" : "panvel",
        "hobbies" : ["singing", "drawing", "dancing"]
    }
}
print(d2)
print(d2["fruit"])
print(d2["fruit"][1])
print(d2["activities"])
print(d2["activities"]["location"])
print(d2["activities"]["hobbies"][2])

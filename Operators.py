# OPERATORS

# 1. Aritmetic opertaors - (+, -, *, /, //, **, %)
a = 10
b = 5

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a**b)
print(a%b)

# 2. Comparison operators (==, >=, <=, !=, >, <, +=, -=, *=, /=, //=, %=)
x = 10
y = 3

print(x == y)
print(x >= y)
print(x <= y)
print(x != y)
print(x > y)
print(x < y)

x+=2
print(x)

y-=1
print(y)

# 3. Logical operators - (AND, OR, NOT)
age = 18
doc = "Aadhar"

print(age>=18 and doc == "Aadhar")
print(age>=18 or doc == "pan")

a1 = (age>=18 and doc == "Aadhar")
print(not(a1))

# 4. Assignment operators - (=)
x1 = 21
name = "sid"

print(x1)
print(name)

# 5. Identity operators - (is, is not)
# m = 10
# n = 10

# print(m == n)
# print(m is n)


l1 = [1,2,3]
l2 = [1,2,3]

# print(l1 == l2)
print(l1 is l2)    # false - l1 and l2 have different memory allocation.

# 6. Membership operators - (in, not in)
fruits = ["apple","mange","kiwi","watermelon"]

print("apple" in fruits)
print("banana" not in fruits)
# print("apple" not in fruits)

# 7. Bitwise operators - (&, |, ~, >>, <<)
m = 5
n = 3

print(m & n)
print(m | n)
"""A DATA STRUCTURE IS A WAY OF ORGANIZING AND STORING MULTIPLE DATA SO THAT IT CAN BE ACCESSED,
MODIFIED, AND PROCESSED EFFICIENTLY."""

"""PYTHON HAS 4 BUILT IN DATA STRUCTURE"""
# 1. LIST
# 2. TUPLE
# 3. SET
# 4. DICTIONARIES


print("------------------------LIST TOPIC---------------------------------")
"""A list is an ordered and mutable collection of elements that allows duplicate values."""

# SYNTAX:-
list_name = ["element1", "element2", "element3", "element14"]

# EX:-
student = ["ikbal", "shirin", "nargish", "sahil"]
print(student)

# LIST ROLES:-
# R1 student is list name
# R2 ikbal shirin nargish this are element
# R3 It can store any type of data in a same list
# R4 list are mutable
# R5 list element maintain there ordered
# R6 Duplicate element allowed
# R7 list element followes indexing position (start from 0)


# EX:-
exList = ["ikbal", 20, 20, True, 1.5, 2 + 10j]
print(exList)

"""INDEXING (start from 0)"""

print(exList[0])
print(exList[1])
print(exList[2])
print(exList[3])
print(exList[4])
print(exList[5])

"""NEGATIVE INDEXING (start from -1)"""

print(exList[-1])
print(exList[-2])
print(exList[-3])
print(exList[-4])
print(exList[-5])
print(exList[-6])

"""LIST SLICING:- EXTRACTING SPECIFIC PORTION OF LIST"""

"""SYNTAX"""
"listName= [start:stop:step]"
# start means from which index to start
# stop means up to which index should slice (always stop before that index)
# step means how far jump each time
# if only 1 value available of indexing thats means where to go and start default value 0 and step default value 1

# EX:-
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4:1])

"""List Methods"""

"""python provides many built in methods to manipulate list methods"""

"M1. append()    --> to add element end of the list"

# EX:-
fruits = ["apple", "banana", "mango"]
print(fruits)

fruits.append("orange")
print(fruits)

"M2. insert()    --> to add element in specific index"

# EX:-
carName = ["BMW", "Audi", "Honda", "Tata"]

carName.insert(1, "Mercedes")
print(carName)


"M3. extends()    --> add all element of a list to another list"

# EX:-
a = [1, 2, 3]
b = [3, 4, 5, 6]

a.extend(b)
print(a)


"M4. remove()    --> Remove specific value form the list, if duplicate Value available then remove first matching value"

# EX:-
x = ["cat", "cow", "cow", "dog", "goat"]

x.remove("cow")
print(x)


"M5. pop()    --> Remove element according to index and return remove elemet"

# EX:-
y = [20, 10, 50, 100]

res = y.pop(1)
res2 = y.pop()

print(y, res, res2)

# Default value always remove last element of the list

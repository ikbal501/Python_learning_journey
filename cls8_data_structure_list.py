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

# INDEXING (start from 0)

print(exList[0])
print(exList[1])
print(exList[2])
print(exList[3])
print(exList[4])
print(exList[5])

# NEGATIVE INDEXING (start from -1)

print(exList[-1])
print(exList[-2])
print(exList[-3])
print(exList[-4])
print(exList[-5])
print(exList[-6])

# """A DATA STRUCTURE IS A WAY OF ORGANIZING AND STORING MULTIPLE DATA SO THAT IT CAN BE ACCESSED,
# MODIFIED, AND PROCESSED EFFICIENTLY."""

# """PYTHON HAS 4 BUILT IN DATA STRUCTURE"""
# # 1. LIST
# # 2. TUPLE
# # 3. SET
# # 4. DICTIONARIES


# print("------------------------LIST TOPIC---------------------------------")
# """A list is an ordered and mutable collection of elements that allows duplicate values."""

# # SYNTAX:-
# list_name = ["element1", "element2", "element3", "element14"]

# # EX:-
# student = ["ikbal", "shirin", "nargish", "sahil"]
# print(student)

# # LIST ROLES:-
# # R1 student is list name
# # R2 ikbal shirin nargish this are element
# # R3 It can store any type of data in a same list
# # R4 list are mutable
# # R5 list element maintain there ordered
# # R6 Duplicate element allowed
# # R7 list element followes indexing position (start from 0)


# # EX:-
# exList = ["ikbal", 20, 20, True, 1.5, 2 + 10j]
# print(exList)

# """INDEXING (start from 0)"""

# print(exList[0])
# print(exList[1])
# print(exList[2])
# print(exList[3])
# print(exList[4])
# print(exList[5])

# """NEGATIVE INDEXING (start from -1)"""

# print(exList[-1])
# print(exList[-2])
# print(exList[-3])
# print(exList[-4])
# print(exList[-5])
# print(exList[-6])

# """LIST SLICING:- EXTRACTING SPECIFIC PORTION OF LIST"""

# """SYNTAX"""
# "listName= [start:stop:step]"
# # start means from which index to start
# # stop means up to which index should slice (always stop before that index)
# # step means how far jump each time
# # if only 1 value available of indexing thats means where to go and start default value 0 and step default value 1

# # EX:-
# numbers = [10, 20, 30, 40, 50]

# print(numbers[1:4:1])

# """List Methods"""

# """python provides many built in methods to manipulate list methods"""

# "M1. append()    --> to add element end of the list"

# # EX:-
# fruits = ["apple", "banana", "mango"]
# print(fruits)

# fruits.append("orange")
# print(fruits)

# "M2. insert()    --> to add element in specific index"

# # EX:-
# carName = ["BMW", "Audi", "Honda", "Tata"]

# carName.insert(1, "Mercedes")
# print(carName)


# "M3. extends()    --> add all element of a list to another list"

# # EX:-
# a = [1, 2, 3]
# b = [3, 4, 5, 6]

# a.extend(b)
# print(a)


# "M4. remove()    --> Remove specific value form the list, if duplicate Value available then remove first matching value"

# # EX:-
# x = ["cat", "cow", "cow", "dog", "goat"]

# x.remove("cow")
# print(x)


# "M5. pop()    --> Remove element according to index and return remove elemet"

# # EX:-
# y = [20, 10, 50, 100]

# res = y.pop(1)
# res2 = y.pop()

# print(y, res, res2)

# # Default value always remove last element of the list


# "M6. clear()    --> Remove all element from the list"

# # EX:-
# movies = ["Ironman", "Thor", "Hulk"]

# movies.clear()
# print(movies)


# "M7. index()    --> Return index of an element"

# # EX:-
# num = [1, 20, 4, 8]

# print(num.index(8))


# "M8. count()    --> Count frequency of element in list"

# # EX:-
# num1 = [20, 80, 70, 70, 50]

# print(num1.count(70))


# "M9. sort()    --> Arrange ascending and descending order of a list "

# # EX:- sort()
# num2 = [20, 10, 1, 70]

# num2.sort()
# print(num2)

# # EX:- Reverse sort()
# num2.sort(reverse=True)
# print(num2)


# "M10. reverse()    --> Reverse the list"

# # EX:-
# num3 = [20, 7, 100, 80]

# num3.reverse()
# print(num3)

# # reverse() is different from sort.(reverse=True) because it don't reverse according to element value just reverse the list"


# "M11. copy()    --> Creat a shallow copy of a list"

# # EX:-
# num4 = [10, 70, 80, 2]

# num5 = num4.copy()
# num5.append(100)

# print(num4)
# print(num5)

# # copy() create a new list and a = b assignment operator (=) both variable point to the exact same list in memory, so changes to one affect the other


"BUILT IN FUNCTION WITH THE LIST"

nNum = [10, 20, 70, 60, 90]

# max()   --> Find the largest element.
print(max(nNum))

# min()   --> Find the smallest element.
print(min(nNum))

# sum()   --> Sum all element in the list
print(sum(nNum))

# sorted()   --> Create a new sorted list
sortNum = sorted(nNum)
print(sortNum)

# Difference btn sort() and sorted() is that sort() modify original list and return it
# On the other hand sorted create a new sorted list

str = ["", 20, "", ""]

# any()   --> Return "True" If there is any truthy element in the list
print(any(str))

# all()   --> Return "True" if all the elements present in the list are truthy
print(all(str))

# in python all values are truethy except 0, 0.0, None, False and empty collections like string (""), list [], dictionary, set, tuple


"LIST LOOPING"

fruits = ["apple", "banana", "avocado", "mango"]

# 1. Direct iteration:-
for fruit in fruits:
    print(fruit)

# 2. Using range()
for i in range(len(fruits)):
    print(fruits[i])

# 3. Using enumerate()
for index, fruit in enumerate(fruits):
    print(index, fruit)

# enumerate provide index and value both

"LIST COMPREHENSION"

# EX:-
numbers = [1, 2, 3, 4, 5]

squares = [num**2 for num in numbers]
print(squares)

even = [num for num in numbers if num % 2 == 0]
print(even)

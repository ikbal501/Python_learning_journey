"TUPLE:-"  # 2nd data structure

"Definition:- A Tuple is an ordered and immutable collectins of element that allows duplicate value"

student = ("ikbal", 21, "assam", True)
print(student)

"RULES:-"
# student is tuple name
# tuple use Parentheses "()"
# and most importent tuple is immutable thats means tuple can't be modified
# tuple maintain there element ordered
# tuple can store different types data types of element in same tuple
# tuple allow duplicate element
# tuple support indexing

print(type(student))

"1. Single element tuple"

ex = (10,)  # ---> We have to use a comma, otherwise it will not be a tuple.
abc = ("a",)
print(ex, abc)
print(type(ex), type(abc))

"2. Without Parentheses"  # this is also called tuple packing

names = "ikbal", "shirin", "nargishs"

print(names)
print(type(names))

"3. Tuple Indexing and Slicing"  # ---> We can indexing and slicing a tuple like list

# indexing:- (Negative/positive )

newTup = ("ikbal", "shirin", "nargish", "sahil", "isha", "mahid")

print(newTup[0])
print(newTup[1])
print(newTup[2])
print(newTup[-1])
print(newTup[-2])

# slicing:-

print(newTup[0:3:1])
print(newTup[0:3:2])
print(newTup[:3])
print(newTup[::-1])

"4. TUPLE METHODS:-"
# Tuple has only 2 built in methods

"M1. count()   ---> same as list count()"

nubs = (10, 70, 80, 10, 80, 90)

print(nubs.count(10))
print(nubs.count(70))
print(nubs.count(80))
print(nubs.count(90))

"M2. index()   ---> same as list index()"

print(nubs.index(10))
print(nubs.index(70))
print(nubs.index(80))
print(nubs.index(90))

"------------OR USING ENUMERATE() FUNCTION--------------"

for index, fruit in enumerate(nubs):
    print(index, fruit)


"5. TUPLE PACKING AND UNPACKING and EXTENDED UNPACKING"

"Tuple packing:- When we combine multiple value in a single tuple is called tuple packing"
# EX:-
student = "Ikbal", 21, "Assam", "india", "morigaon"

print(student)
print(type(student))

"Tuple unpacking:- When we assign tuple value in multiple variables is called tuple unpacking"

# EX:-

name, age, state, country, District = student

# Need to variable and tuple element same quantity

print(f"Name: {name}")
print(f"Age: {age}")
print(f"State: {state}")
print(f"Country: {country}")
print(f"District: {District}")

"Extended unpacking using (*)"  # ---> Extended always return list result

name, *middle, last = student

print(f"Name: {name}")
print(f"Middle: {middle}")
print(f"Last: {last}")

"6. Built in Function in tuple ---> same as list built in function"

numbers = (10, 20, 30, 40, 50)

print(len(numbers))  # 5
print(max(numbers))  # 50
print(min(numbers))  # 10
print(sum(numbers))  # 150
print(sorted(numbers))  # sorted also return list result

"EXCEPTION:- Tuple are immutable but any mutable data structure inside the tuple will be make tuple mutable"

# EX:-

tupex = (10, 70, 40, [20, 80, 50])

print(len(tupex))
# Output 4 because 20 80 50 all together is one tuple element and 10 70 40 remaining 3 element

import copy

copytuple = copy.deepcopy(tupex)
copytuple[3][1] = 35
print(copytuple)

copytuple2 = copy.deepcopy(tupex)
copytuple2[3].append(100)
print(copytuple2)

copytuple = copy.deepcopy(tupex)
copytuple[3].remove(50)
print(copytuple)

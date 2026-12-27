"SET:-"  # 3rd Data Structure

"Definition:- Set is an unordered mutable collection of unique element"

numbers = {10, 20, 30, 10, 20}  # noqa: B033, RUF100
print(numbers)  # ---> Automatically remove duplicate element
# Set usecurly braces {}
# Set only store hashable data types
# In set mutable value not allowed
# But tuple allowed if tuple contain only only hasahable data types
students = ["Ikbal", "Rahul", "Aman", "ikbal", "Rahul"]

uniqStu = set(students)
print(uniqStu)  # ---> 1 Rahul will remove and both Ikbal ikbal will stey
# because Python case sensitive 'I' and 'i' is different


"SET PROPERTIES"
# 1. Unorderd ---> set don't maintain element ordered

# 2. Set does't allow duplicate element
numbers = {10, 20, 30, 10, 20}  # noqa: B033, RUF100
print(numbers)  # ---> Automatically remove duplicate element

# 3. Set are mutable
num = {10, 15, 20, 25}

num.add(30)
print(num)

# 4. Set does't support indexing
"print(num.index(1))"  # ---> It will through an attribute error

"Empty Set"
a = {}
print(type(a))  # ---> It a dictionary not a set

emptSet = set()
print(type(emptSet))

"SET METHODS"

"M1. Add()   ---> Add a new element in the set if not exist before"

# EX:-
numb = {10, 30, 80}

numb.add(40)
print(numb)

numb.add(10)
print(numb)  # Python remove automatically duplicate element


"M2. Update()   ---> To add multiple elements at once "

numb2 = {10, 30, 80}

numb2.update([11, 33, 88])
print(numb2)
# ---> Update method only accept iterable object like - STRING, LIST, TUPLE, SET, DICTIONARIES KEY


"M3. Remove()   ---> Remove specific element"

numb3 = {10, 30, 80}

numb3.remove(10)  # ---> If element does't exist it will through a keyError
print(numb3)


"M4. Discard()   ---> It also remove specific element but if element does't exist it will not through an error"

numb4 = {10, 30, 80}

numb4.discard(80)
print(numb4)
numb4.discard(100)
print(numb4)


"M5. Pop()   ---> Pop remove any random element from the list"

numb5 = {10, 30, 80}

res = numb5.pop()
print(numb5, res)


"M6. Clear()   ---> Remove all element from the set"

numb6 = {10, 30, 80}

numb6.clear()
print(numb6)


"M7. Copy()   ---> Create shallow copy of a set"

numb7 = {10, 30, 80}

a = numb7.copy()
a.add(100)

print(a)
print(numb7)


"M8. issubset()"

a = {10, 20, 30}
b = {10, 20, 30, 40, 50}

print(a.issubset(b))  # Check all element of A is Available in set B.
print(b.issubset(a))  # Check all element of B is Available in set A.


"M9. issuperset()"

a = {10, 20, 30, 40, 50}
b = {10, 20, 30}

print(a.issuperset(b))  # Check all element of B is Available in set A.
print(b.issuperset(a))  # Check all element of A is Available in set B.


"M10. isdisjoint()"

a = {10, 20, 30}
b = {40, 50}
c = {50, 60, 70}

print(a.isdisjoint(b))  # Return True if they have no matching elements
print(b.isdisjoint(c))  # Return False if they have at least one matching elements


"MATHEMATICAL SET OPERATIONS"

"OP1. 1. Union '|' and union() method"

a = {10, 20, 30, 40, 50}
b = {40, 50, 60, 70}
c = {100, 110, 120}

print(a | b)  # Combination of both a and b's unique element
print(a | b | c)  # Combination of a, b and c unique element

"Using Union() method"

print(a.union(b))
print(a.union(b, c))


"OP2 Intersection '&' and intersection() method"

a = {10, 20, 30, 40, 50, 60}
b = {40, 50, 60, 70}
c = {50, 60, 110, 120}

print(a & b)  # Find common element
print(a & b & c)  # Find common element

"Using intersection() method"

print(a.intersection(b))
print(a.intersection(b, c))


"OP3 Difference '-' and difference() method"

a = {10, 20, 30, 40, 50, 60}
b = {40, 50, 60, 70}
c = {50, 60, 110, 120}

print(a - b)  # a - b means elements present in a but absent from b.
print(a - b - c)  # a - b - c means element present in 1 but absent b and c

"Using differece() method"

print(a.difference(b))
print(a.difference(b, c))


"OP4 Symmetric Difference '^' and symmetric_difference() method"

a = {10, 20, 30, 40, 50, 60}
b = {40, 50, 60, 70}

print(a ^ b)  # Return unique element of a and b and remove common element

"Using symmetric_difference() method"

print(a.symmetric_difference(b))

"SET COMPREHENSION"

numbs = {2, 3, 4, 5}

sq = {numbe**2 for numbe in numbs}
print(sq)

numbs2 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

evn = {num for num in numbs2 if num % 2 == 0}
print(evn)

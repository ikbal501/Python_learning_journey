"SET:-"  # 3rd Data Structure

"Definition:- Set is an unordered mutable collection of unique element"

numbers = {10, 20, 30, 10, 20}  # noqa: B033
print(numbers)  # ---> Automatically remove duplicate element
# Set usecurly braces {}

students = ["Ikbal", "Rahul", "Aman", "ikbal", "Rahul"]

uniqStu = set(students)
print(uniqStu)  # ---> 1 Rahul will remove and both Ikbal ikbal will stey
# because Python case sensitive 'I' and 'i' is different


"SET PROPERTIES"
# 1. Unorderd ---> set don't maintain element ordered

# 2. Set does't allow duplicate element
numbers = {10, 20, 30, 10, 20}  # noqa: B033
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

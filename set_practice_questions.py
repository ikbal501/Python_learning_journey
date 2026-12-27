"Q1. Given list"

numbers = [10, 20, 10, 30, 20, 40, 50, 30]

# Convert the list into a set.
# Print the unique elements.
# Print the total number of unique elements.
# Check whether 40 exists in the set.

convert = set(numbers)
print(f"Unique element: {convert}")
print("count:", len(convert))
print("is 40 present:", {40}.issubset(convert))


"Q2. Given set"

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

# FIND:-
# Union
# Intersection
# Difference (A - B)
# Symmetric Difference

print(f"Union: {A | B}")
print(f"Intersection: {A & B}")
print(f"Difference (A - B): {A - B}")
print(f"Symmetric difference: {A ^ B}")


"Q3. Given a list"

students = ["Ikbal", "Rahul", "Aman", "Ikbal", "Rahul", "Rohit"]

# Create a program that:
# Finds unique student names.
# Finds the number of unique students.
# Checks whether "Aman" exists.
# Checks whether "Priya" exists.

cnvrtName = set(students)
print(f"Unique names: {cnvrtName}")
print("Count:", len(cnvrtName))
print("is Aman present:", {"Aman"}.issubset(cnvrtName))
print("is Priya present:", {"Priya"}.issubset(cnvrtName))


"Q4. Given student list"

pythonStudents = {"Ikbal", "Rahul", "Aman", "Rohit"}
javaStudents = {"Rahul", "Aman", "Priya", "Neha"}

# Find:
# Students learning both languages.
# Students learning only Python.
# Students learning only Java.
# Students learning at least one language.

print(f"Both languages: {pythonStudents & javaStudents}")
print(f"Only Python: {pythonStudents - javaStudents}")
print(f"Only java: {javaStudents - pythonStudents}")
print(f"At least one language: {pythonStudents | javaStudents}")


"Q5. Given a list"

numbers = [10, 20, 10, 30, 40, 20, 50, 30, 60]

# Create a function that:
# Removes all duplicate elements using Set.
# Returns the unique elements as a List.
# Does not modify the original list.
# Also returns the count of unique elements.


def setfunc(numbers):
    remv = set(numbers)
    unqList = []
    for i in remv:
        if i not in unqList:
            unqList.append(i)
    return f"Unique list: {unqList}, Count: {len(remv)}"


print(setfunc(numbers))
print(numbers)

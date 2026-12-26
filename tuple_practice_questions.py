"@1. Create a tuple containing 10 numbers."
# Find the largest number.
# Find the smallest number.
# Calculate the sum.
# Calculate the average.

num = (20, 70, 80, 12, 46, 79, 30, 78, 10, 48)

print(max(num))
print(min(num))
print(sum(num))
print(sum(num) / 10)


"@2. From given tuple"
# Find the index of "Mango".
# Count how many times "Apple" occurs.
# Print the last element.
# Extract the first three elements using slicing.

fruits = ("Apple", "Banana", "Mango", "Apple", "Orange")

print(fruits.index("Mango"))
print(fruits.count("Apple"))
print(fruits[-1])
print(fruits[:3])


"@3. Unpack the tuple into four variables and print each variable separately."

student = ("Ikbal", 21, "Assam", 85)

name, age, state, length = student
print(name)
print(age)
print(state)
print(length)


"@4. Use tuple unpacking with * to get:"
# First element separately.
# Last element separately.
# All middle elements in a separate variable.

numbers = (10, 20, 30, 40, 50, 60)

first, *middle, last = numbers
print(first)
print(middle)
print(last)


"@5. from given tuple create a program that"
# Prints every student's name and marks.
# Finds the student with the highest marks.
# Calculates the average marks.
# Does not modify the original tuple.

students = (("Ikbal", 85), ("Rahul", 90), ("Aman", 75), ("Rohit", 95))


def namMrks(students):
    for i in range(len(students)):
        print(f"Student name: {students[i][0]}, marks: {students[i][1]}")


namMrks(students)


def highMarks(students):
    marks = []
    for i in range(len(students)):
        marks.append(students[i][1])
    index = marks.index(max(marks))
    print(f"Highest marks: {students[index][0]}, Marks: {max(marks)}")


highMarks(students)


def avgmrks(students):
    marks = []
    for i in range(len(students)):
        marks.append(students[i][1])
    return f"Average Marks: {sum(marks) / len(students)}"


res = avgmrks(students)
print(res)

print(students)

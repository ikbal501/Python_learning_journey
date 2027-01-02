"@1. Create a Dictionary containing:"

# name: Ikbal
# age: 21
# language: Python
# is_student: True

student = {"name": "Ikbal", "age": 21, "language": "Python", "is_student": True}


"Q2. Access and Update of an given dictionary "

student = {"name": "Ikbal", "age": 21, "course": "Python", "marks": 85}

# Tasks:-
# Print student name.
# Print student age.
# Update marks to 95.
# Add "city": "Nagaon".
# Print the final Dictionary.

print(student["name"])
print(student["age"])
student["marks"] = 95
student["city"] = "Nagaon"
print(student)


"Q3. Safe Access of a given dictionary"

employee = {"name": "Rahul", "salary": 30000, "department": "IT"}

# Tasks:-
# Access salary using get().
# Access "experience" using get().
# If experience doesn't exist, return 0.

print(employee.get("salary"))
print(employee.get("experience", 0))


"Q4. Deletion of a given dictionary"

product = {"name": "Laptop", "price": 50000, "brand": "HP", "stock": 10}

# Tasks:-
# Delete "brand" using del.
# Remove "stock" using pop() and store its returned Value.
# Print the removed Value.
# Print the final Dictionary.

del product["brand"]
rmVel = product.pop("stock")
print(rmVel)
print(product)


"Q5. iteration of a given dictionary"

marks = {"Math": 90, "Science": 85, "English": 80, "Computer": 95}

# Tasks:-
# Print all Keys.
# Print all Values.
# Print each subject with its marks.
# Calculate total marks.
# Calculate average marks.

for key in marks:
    print(key)


for vel in marks.values():
    print(vel)


for key, vel in marks.items():
    print(key, ":", vel)


totalMarks = sum(marks.values())
print(totalMarks)
print(f"average marks is: {totalMarks / len(marks)}")


"Q6. Frequency counter of a given dictionary"

numbers = [10, 20, 10, 30, 20, 10, 40, 30, 20]

# Create a program that:-
# Counts the frequency of every number.
# Stores the result in a Dictionary.
# Prints the final Dictionary.

count = {}

for num in numbers:
    count[num] = numbers.count(num)

print(count)

"---------------------------OR-----------------------------------"

count2 = {}

for num in numbers:
    count2[num] = count2.get(num, 0) + 1

print(count2)

"Q7. Use keys(), value(), item() in given dictionary"

employee = {"name": "Rahul", "age": 25, "salary": 35000, "department": "IT"}

# Print all Keys.
# Print all Values.
# Print all Key-Value pairs.

print(employee.keys())
print(employee.values())
print(employee.items())

"Q8. Use update in given dictionary"

student = {"name": "Ikbal", "age": 21}

# Update age to 22.
# Add course "Python".
# Add city "Nagaon".

student.update({"age": 22})
student.update({"course": "Python", "city": "Nagaon"})
print(student)


"Q9. Use setdefault in given dictionary"

product = {"name": "Laptop", "price": 50000}

# Use setdefault() to get "name" with default "Computer".
# Use setdefault() to add "brand" with value "HP".
# Print the final Dictionary.

res = product.setdefault("name", "Computer")
print(res)

product.setdefault("Brand", "HP")
print(product)


"Q10. Use fromkeys()"

subjects = ["Math", "Science", "English", "Computer"]

# Create a Dictionary where every subject has an initial Value of 0.

newDict = dict.fromkeys(subjects, 0)
print(newDict)


"Q11. Use copy() in given dictionary"

original = {"name": "Ikbal", "age": 21, "course": "Python"}

# Create a copy.
# Change the copied Dictionary's age to 22.
# Add "city": "Nagaon" to the copy.
# Print both Dictionaries and verify that the original remains unchanged.

copyDict = original.copy()
copyDict["age"] = 22
copyDict["city"] = "Nagaon"

print(original)
print(copyDict)


"Q12. Given nums list, create a dictionary where each number is the key and its square is the value."

nums = [1, 2, 3, 4, 5]

sqDict = {n: n**2 for n in nums}
print(sqDict)

"Q13. Given fruits list, create a dictionary where each fruit is the key and its length is the value."

fruits = ["apple", "banana", "mango", "orange", "papaya", "kiwi", "avocado"]

frutDict = {fruits[f]: len(fruits[f]) for f in range(len(fruits))}
print(frutDict)

"Q14. Given nums list, create a dictionary containing only numbers greater than 20, with their cubes as values."

nums = [10, 15, 20, 25, 30]

cubeDict = {n: n**3 for n in nums if n > 20}
print(cubeDict)

"Q15. Given Student and their marks, create a new dictionary containing only students who scored 80 or above."

stuMarks = {"Rahul": 75, "Aman": 90, "Ikbal": 85}

newDict = {keys: val for keys, val in stuMarks.items() if val >= 80}
print(newDict)

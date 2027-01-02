"DICTIONARY:- A Python dictionary is a mutable, built-in collection of key-value pairs where each unique key maps to an associated value."

"---------------------------------PART 1------------------------------------------"

# EX:-
student = {"name": "Ikbal", "age": 21, "course": "Python", "marks": 85}
print(student)

# student is dictionary name
# dictionary use Curly braces
# name, age, course, marks are key
# ikbal, 21, python, 85 is value
# Dictionary key must be hashable and unique, value can mutable, immutable and duplicate


print(student["name"])
print(student["age"])
print(student["course"])
print(student["marks"])

"DICTIONARY IS MUTABLE"

# EX:-
student["name"] = "shirin"
print(student)


"DUPICATE KEY"

# EX:-
stu = {"name": "ikbal", "age": 21, "name": "shirin"}  # noqa: F601, RUF100
print(stu)
# If we use a duplicate key Later value overwrites previous value.


"DUPLICATE VALUE"

# EX:-
marks = {"science": 98, "math": 100, "english": 74, "physics": 98}

print(marks)

a = 10


"KEY MUST BE HASHABLE:- "
# string, integers, bool, float, complex, frozenset and suitable tuple are allowed

# EX:-
data = {
    "name": "ikbal",
    10: 10,
    True: 1,
    1.2: 12 / 10,
    2 + 10j: "complex",
    frozenset({10, 20, 30}): "hello",
    (2, 4): "tuple key",
}

print(data)

# list, set, dictionary can't be dictionary key

"EMPTY DICTIONARY:-"

# EX:-
stu2 = {}
print(stu2)
print(type(stu))

"2ND METHOD TO CREATE DICTIONARY:-"

# EX:-
stu3 = dict(name="Ikbal", age=21)  # noqa: C408, RUF100
print(stu3)
print(type(stu3))


"-------------------------------PART 2-------------------------------------------------"

"1. ACCESSING DICTIONAY VALUE"
# 2 main methods to access dictinay value

"M1. Using square brackets []"

studentData = {
    "name": "ikbal",
    "age": 21,
    "subject": "python",
    "Vill": "Datialbori",
    "Height": 6,
}

print(studentData["subject"])
print(studentData["age"])
print(studentData["Vill"])
# print(studentData["marks"])  # keyError
# if key does't exist it will give an error

"M2. Using get()"

print(studentData.get("name"))
print(studentData.get("Height"))
print(studentData.get("marks"))  # return non
# if key does't exist it will return non

# Default value
print(studentData.get("marks", 0))
# if marks key does't exist it will return default value 0


"2. ADDING NEW KEY-VALUE PAIRS"
# In dictionary adding new key value pair use square brackets

# EX:-
subMarks = {"math": 100, "physics": 98, "english": 78}

subMarks["chemistry"] = 74
subMarks["Botany"] = 51
subMarks["zology"] = 53
subMarks["assamese"] = 77
# If key already exists, then add no new entry. Just update the old value with the new.

print(subMarks)


"3. UPDATING DICTIONARY VALUE"

stuInfo = {"name": "Ikbal", "age": 20, "subject": "JavaScript"}

stuInfo["age"] = 21
stuInfo["subject"] = "Python"

print(stuInfo)


"4. DELETING KEY VALUE PAIRS"
# Dictionay has many methods to delete element

"M1. del"

# EX:-
stuInfo1 = {"name": "ikbal", "age": 21, "subject": "Python"}

del stuInfo1["age"]
print(stuInfo1)

"M2. pop()"

# EX:-
stuInfo2 = {"name": "ikbal", "age": 21, "subject": "Python"}

result = stuInfo2.pop("name")
# pop() return deleted value

print(stuInfo2)
print(result)

"M3. popitem()"

# EX:-
stuInfo3 = {"name": "ikbal", "age": 21, "subject": "Python"}

result2 = stuInfo3.popitem()
# popitem() remove last key-value from the dictionary and return

print(stuInfo3)
print(result2)

"M4. clear()"

# EX:-
data = {"name": "ikbal", "age": 21}

data.clear()
# Delete all key-value from the dictionary

print(data)


"5. CHECKING WHEATHER A KEY EXIST."

# Membership operator used 'in'

# EX:-
stuData = {"name": "Ikbal", "age": 21}

print("name" in stuData)  # True
print("marks" in stuData)  # False
# in by default checked keys not values

# for checking values:-
print("Ikbal" in stuData.values())  # True
print(80 in stuData.values())  # False


"6. DICTIONAY LENGTH"

# EX:-
stuData2 = {"name": "Ikbal", "age": 21, "subject": "Python"}

print(len(stuData2))
# Length count total key-value pairs


"7. NESTED DICTIONARY"
# Dictionary inside a dictionary

# EX:-
studentData = {
    "student1": {"name": "ikbal", "age": 21, "subject": "Python", "Phn no": 9864441998},
    "student2": {"name": "shirin", "age": 22, "subject": "BA", "Phn no": 8822686809},
    "student3": {"name": "nargish", "age": 23, "subject": "BSc", "Phn no": 8822821573},
    "student4": {"name": "sahil", "age": 20, "subject": "MBBS", "phn no": 8486495461},
}

print(studentData["student1"]["name"])
print(studentData["student2"]["age"])
print(studentData["student3"]["subject"])
print(studentData.get("student4").get("phn no"))


"ITERATING THROUGH A DICTIONARY"
# We can play loop through dictionary element

# EX:- Loop through key

stuinfo = {"name": "ikbal", "age": 21, "subject": "Python"}

for key in stuinfo:
    print(key)

# Loop through value
for value in stuinfo.values():
    print(value)

# Loop through key-value pairs
for key, value in stuinfo.items():
    print(f"{key}: {value}")


"PRACTICAL EXAMPLE"

"Q. Count frequency of an element"

numbers = [10, 20, 10, 30, 20, 10]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)

"Q. Calculate total marks and percentage (%)"

marks = {
    "math": 100,
    "physics": 98,
    "chemistry": 71,
    "english": 77,
    "assamese": 80,
    "zology": 43,
    "botany": 41,
}

totalMarks = sum(marks.values())
percantage = totalMarks / len(marks)

print(totalMarks)
print(percantage)
print(min(marks.values()))


marks = {"Ikbal": 85, "Rahul": 90, "Aman": 95}

highest = max(marks, key=marks.get)

print(highest)
print(marks[highest])

"--------------------------------PART 3-----------------------------------------------"

"DICTIONARY METHODS"

"M1. keys()"
# It return only all keys of the dictionary

student = {"name": "Ikbal", "age": 21, "course": "Python"}

# EX:-
print(student.keys())
# By default keys return return dict_keys([]).

print(list(student.keys()))
# For list we use lsit like this

"M2. values()"
# It return only all value of the dictionary

# EX:-
print(student.values())
# By default values return  return dict_values([]).

print(list(student.values()))
# For list we use lsit like this

"M3. Items()"

stuMarks = {
    "Math": 98,
    "Physics": 92,
    "Chemistry": 81,
    "Assamese": 77,
    "English": 74,
    "Biology": 56,
}

print(stuMarks.items())

"M4. Update()"
# Updating or adding multiple key-value pairs in existing dictionary

# EX1:- Adding new key-value
student = {"Name": "Ikbal", "Age": 21, "Subject": "Python"}

student.update({"Vill": "Borbori", "Phn No.": 9864441998})
print(student)

# EX2:- Updating existing key
student.update({"Vill": "Datialbori"})
print(student)

"M5. Setdefault()"
# This method is important:-

# EX1:- If key already exist then it will return Original value, not overwrite the value and dictionary still same
student = {"name": "ikbal", "age": 21}
res = student.setdefault("name", "Ikbal")

print(res)
print(student)

# EX2:- If key does't exist it will add new key-value pair and return the value and modify the original dictionary
res2 = student.setdefault("subject", "Python")
print(res2)
print(student)

"M6. Copy()"  # Create shallow copy of the dictionary

student = {"name": "Ikbal", "age": 21, "Subject": "Python"}

copyStu = student.copy()
copyStu["age"] = 22
print(student)
print(copyStu)

"M7. Fromkey()"
# This method create new dictionay from given keys and assign samne initial value to all keys

# EX:-

subject = ["Math", "Science", "Biology,"]

newDict = dict.fromkeys(subject, 30)
exDict = dict.fromkeys(subject)
# If we don't provide default value it will retun value as non

print(newDict)
print(exDict)

"DICTIONARY COMPREHENSION"  # Dcitionary comprehension is a shorter way to create a dictionary using single line of code

# EX1:-
nums = [1, 2, 3, 4, 5, 6]
sqDict = {n: n**2 for n in nums if n % 2 == 0}

print(nums)
print(sqDict)

# EX2:-
names = ["ikbal", "shirin", "nargish", "sahil", "isha"]
UpperDict = {nm: nm.upper() for nm in names}

print(names)
print(UpperDict)

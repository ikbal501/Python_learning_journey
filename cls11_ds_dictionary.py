"DICTIONARY:- A Python dictionary is a mutable, built-in collection of key-value pairs where each unique key maps to an associated value."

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
stu3 = dict(name="Ikbal", age=21)  # noqa: C408
print(stu3)
print(type(stu3))

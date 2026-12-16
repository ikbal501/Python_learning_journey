"""A LOOP IN PYTHON IS A CONTROL FLOW OF STATEMENT THAT REPEAT A BLOCK OF CODE MULTIPLE TIME,
EATHER FOR EACH ITEM IN A SEQUENCE OR LONG AS A CONDITION REMAINS TRUE"""

# IN PYTHON THERE IS ONLY 2 TYPES OF LOOP
# 1. FOR LOOP
# 2. WHILE LOOP

"""FOR LOOP EXAMPLE"""
# SYNTAX (usng range function):- for i(variable) in range(strat, stop, step):
#                    code execution

# for i in range(1, 100, 2):
#    print(i)

for i in range(1, 101, 2):
    print(f"{i}:ikbal")  # PRINT 1: IKBAL TO 100: IKBAL

fruits = [
    "apple",
    "banana",
    "orange",
    "Watermelon",
    "guava",
    "kiwi",
    "avocado",
    "pinaple",
    "mango",
]

for fruit in fruits:
    print(fruit)


student = {
    "name": "ikbal",
    "age": 21,
    "phn no.": 9864441998,
    "state": "assam",
    "vill": "datialbori",
}

for value in student.items():
    print(f" {value}")

for key in student:
    print(key)

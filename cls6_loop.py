"""PYTHON HAS ONLY 2 TYPES OF LOOP"""
# 1. FOR LOOP
# 2. WHILE LOOP

"""FOR LOOP"""
"""USE TO REPEAT A BLOCK OF CODE A FIXED NUMBER OF TIME OR ITERATE OVER A SEQUENCE"""
# SYNTAX (usng range function):- for i(variable) in range(strat, stop, step):
#                    code execution

""" for i in range(1, 100, 2):
        print(i)"""

for i in range(1001, 2):
    print(f"{i}:ikbal")  # PRINT 1: IKBAL TO 100: IKBAL


"""SYNTAX (without range function):"""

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


"""WHILE LOOP"""
"""USE TO REPEAT A BLOCK OF CODE AS LONG AS GIVEN CONDITION IS TRUE"""

"""SYNTAX"""
# while condition:
#    code to execute

# ex:
count = 0

while count <= 10:
    print(count)
    count += 2


"""NESTED LOOP"""
"""LOOP IN SIDE OF AN ANTHER LOOP"""

for i in range(3):
    for j in range(4):
        for k in range(5):
            print(i, j, k)


"""LOOP CONTROL STATEMENT"""
"""USED TO CONTROL NORMAL EXECUTION FLOW OF A LOOP"""
"""PYTHON HAS 3 IMPORTENT CONTROL STATEMENT"""

# 1. BREAK
# 2. CONTINUE
# 3. PASS

"""BREAK STATEMENT"""
"""TERMINATE THE EXECUTION IF CONDITION IS TRUE"""

# EX:-
for i in range(1, 10):
    if i == 5:
        break
    print(i)


"""CONTINUE STATEMENT"""
"""SKIP 1 STEP AND CONTINUE THE NEXT EXECUTION"""

# EX:-
for i in range(1, 10):
    if i == 4:
        continue
    print(i)


"""PASS STATEMENT"""
"""USED TO WRITE ANY CODE IN FUTURE AND IT BEHAVE LIKE NORMAL FOR LOOP"""

# EX:-
for i in range(10):
    if i == 6:
        pass
    print(i)


# 5 TABLE:-
for i in range(5, 51, 5):
    print(i)

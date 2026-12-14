"""CONDITIONAL STATEMENT"""

"""THERE IS ONLY 4 CONDITIONAL STATEMENT"""
# 1. IF
# 2. IF-ELSE
# 3. IF-ELIF-ELSE
# 4. NASTED IF

"""IF STATEMENT"""

age = 18

if age >= 18:
    print("you are eligible to vote")


"""IF-ELSE STATEMENT"""

age = 17

if age >= 18:
    print("you are eligible for vote")
else:
    print("you are not eligible to vote")


"""IF-ELIF-ELSE"""

age = 80

if age >= 80:
    print("you are not eligible to vote and you are expired 😂")
elif age >= 18:
    print("you are eligible to vote")
else:
    print("you are too young to vote")


"""NESTED CONDITIONAL STATEMENT"""

age = 19
hasId = True

if age >= 18:
    if hasId:
        print("you are allowed")
else:
    print("you are not allowed")


"""LOGICAL CONDITION"""

if age >= 18 and hasId:
    print("you are allowed")
else:
    print("you are not allowed")


if 10:
    print("hello")

if "":
    print("JavaScript")
else:
    print("Python")

"""CHECK NUMBER EVEN OR ODD"""

num = int(input("enter any number: "))

if (num // 2) * 2 == num:
    print("num is even")
else:
    print("num is odd")

"""FUNCTION IS A BLOCK OF CODE THAT PERFOME A SPACIFIC TASK WHEN IT CALLED"""

# SYNTAX:-
"""def functionName():
    #code to execute
functionName()"""


# def IS PYTHON KEYWORD STAND FOR DEFINE USER FUNCTION
# FunctionName IS NAME OF FUNCTION. IT CAN BE A ANYTHING EXCEPT PYTHON RESERVE KEYWORD
# functionName() is way to call the function


# EX:- simple function
def hello():
    print("hello ikbal")


hello()


# EX:- using argument and parameter
def greet(name):
    print(f"HI {name}")


greet("ikbal")

# name is parameter of the function
# "ikbal" actual value given to the parameter when function called is argument
# this is also called positional argument


# EX:- using return keyword
def add(a, b):
    multi = a * b
    sum = a + b
    return multi, sum


multi, sum = add(10, 20)
print(multi)
print(sum)


# EX:- Function using default parameter
def wellcome(name, age=21):
    print(f"{name} is {age} years old")


wellcome("ikbal")


# EX:- Function using keyword argument
def userInfo(name, role, level):
    print(f"{name} is a {level} grade {role}")


userInfo(role="student", name="ikbal", level="1st")

# Argument positions changes but using keyword argument they still Intacted.


# Checking palindrome or not using function
def isPalindrome(str):
    reStr = ""
    for i in range(len(str) - 1, -1, -1):
        reStr += str[i]

    if str == reStr:
        return f"{str} is Palindrome string"
    else:
        return f"{str} is not a palindrome string. "


result = isPalindrome(
    str(input("Enter any string you want to check palindrome or not: "))
)
print(result)


# EX:- Arbitrary Positional arguments (*args)
def sumMay(*args):
    sum = 0
    for i in args:
        sum += i
    return sum


print(sumMay(10, 20, 30))


# EX:- Arbitrary keyword argument ()
def studentDetails(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")


studentDetails(name="ikbal", age=21, vill="datialbori")


# Lambda function:-
sum = lambda x, y: x + y
print(sum(2, 5))

# lambda function is easy to use for Anonymous function
# Always use the lambda keyword to make a lambda function.


def add_numbers(*args):
    total = 0
    for i in args:
        total += i
    return total


print(add_numbers(1, 2, 3, 4, 5))

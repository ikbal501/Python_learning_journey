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


# EX:- using return keyword
def add(a, b):
    multi = a * b
    sum = a + b
    return multi, sum


multi, sum = add(10, 20)
print(multi)
print(sum)

print("Q1. Create a function named greet() that accepts a person's name and prints")


def gret(name):
    if name.replace(" ", "").isalpha():
        print(f"Hello {name}, welcome to python")
    else:
        print(f"{name} is invalid, please enter a valid name (only latter)")


gret(str(input("Enter any name you want: ")))


print("Q2. Create a function square() that accepts a number and returns its square.")


def square(num):
    return num**2


print(square(int(input("Enter any number you want to square: "))))


print("Q3. Create a function that accepts 5 subject marks and returns their average")


def markAvg(**avg):
    total = 0
    for i in avg.values():
        total += i
    return total / len(avg)


print(markAvg(eng=80, scn=88, math=72, bio=65, asm=77))

print("Q4. Build a Simple Calculator")


def calculator(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "divisor can't be 0"
        else:
            return num1 / num2
    else:
        return f"{operator} is invalid expression, give valid Expression from this list (+, -, *, /)"


num1 = float(input("Enter 1st number: "))
num2 = float(input("Enter 2nd number: "))
operator = input("Enter expression (+, -, *, /): ")


result = calculator(num1, num2, operator)
print(result)


print("Q5. Create a function that accepts three numbers and returns the largest number")


def largNum(numb1, numb2, numb3):
    if numb1 >= numb2 and numb1 >= numb3:
        return f"{numb1} is largest number"
    elif numb2 >= numb1 and numb2 >= numb3:
        return f"{numb2} is largest number"
    else:
        return f"{numb3} is largest number"


numb1 = int(input("Enter any number: "))
numb2 = int(input("Enter any number: "))
numb3 = int(input("Enter any number: "))

outPut = largNum(numb1, numb2, numb3)
print(outPut)

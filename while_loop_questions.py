import random

# print("Q1. Separate each digit of a number and print it on the new line")

# num = int(input("enter any number you want to separate: "))

# while num > 0:
#     print(num % 10)
#     num //= 10


# print("Q2. Accept a number and print its reverse")

# num2 = int(input("enter any number you want to reverse: "))
# reverse = 0

# while num2 > 0:
#     reverse = reverse * 10 + num2 % 10
#     num2 //= 10

# print(reverse)


# print("Q3. Accept a number and check if it is a pallindromic number")

# num3 = int(input("Enter any number you want to check if it is a palindrome or not: "))

# copyNum3 = num3
# reverse2 = 0

# while num3 > 0:
#     reverse2 = reverse2 * 10 + num3 % 10
#     num3 //= 10

# if len(str(copyNum3)) > 1:
#     if copyNum3 == reverse2:
#         print(f"{copyNum3} is a palindrome number")
#     else:
#         print(f"{copyNum3} is not a palindrome number")
# else:
#     print(
#         f"{copyNum3} is not a valid number because it has single digit."
#         " to check the number is palindrome or not Should be more than one digit"
#     )


print("Q4. make a random number guessing game with python")

ranNum = random.randint(1, 100)

tries = 0
while True:
    gusNum = int(input("Guess the number 1 to 100: "))
    if ranNum == gusNum:
        tries += 1
        print(f"{gusNum} is correct answer. you guess it right in {tries}th Attempts")
        break
    elif gusNum > ranNum:
        print(f"{gusNum} is not correct answer. try lower")
        tries += 1
    else:
        print(f"{gusNum} is not a correct answer. try higher")
        tries += 1

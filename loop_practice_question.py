print("Q1. Accept an integer and Print hello world n times.")

n = int(input("Enter any number: "))

for i in range(1, (n + 1)):
    print("hello world")


print("Q2. Print natural number up to n")

for i in range(1, (n + 1)):
    print(i)


print("Q3. Reverse for loop. Print n to 1")

for i in range(n, 0, -1):
    print(i)


print("Q4. Take a number as input and print its table.")

for i in range(n, (n * 10) + 1, n):
    print(i)


print("Q5. Sum up to n terms.")

sum = 0
for i in range(1, (n + 1)):
    sum += i
print(sum)


print("Q6. Factorial of a number.")

factorial = 1
for i in range(1, (n + 1)):
    factorial *= i
print(factorial)


print("Q7. Print the sum of all even & odd numbers in a range separately")

sumOd = 0
sumEvn = 0
for i in range(150 + 1):
    if i % 2 == 0:
        sumEvn += i
    else:
        sumOd += i

print(sumEvn)
print(sumOd)


print("Q8. Print all the factors of a number.")

for i in range(1, n + 1):
    if n % i == 0:
        print(i)


print("Q9. QAccept a number and check if it a perfect number or not.")

perfectNum = 0
for i in range(1, n):
    if n % i == 0:
        perfectNum += i


if (perfectNum) == n:
    print(f"ANS: {n} is a perfect number")
else:
    print(f"ANS: {n} is not a perfect number")


print("Q10. Check wether the number is prime or not.")

prime = 0
for i in range(1, n + 1):
    if n % i == 0:
        prime += 1

if prime == 2:
    print(f"ANS: {n} is a prime number")
else:
    print(f"ANS: {n} is not a prime number")


print("Q11. Reverse a string without using in build functions.")

str = str(input("enter any name: "))
restr = ""

for i in range(len(str) - 1, -1, -1):
    restr += str[i]
print(restr)

print("Q12. Check string is Palindrome or not")

if str == restr:
    print(f"ANS: {str} is a palindrome string")
else:
    print(f"ANS: {str} is not a palindrome string")

print("Q13. Count all letters, digits, and special symbols from a given string")

# str1 = input("enter anything you want: ")
str1 = "AWQZ97558saw@#!AQ"

chr = 0
sym = 0
digit = 0
upper = 0
lower = 0
for i in str1:
    if i.isnumeric():
        digit += 1
    elif i.isupper():
        upper += 1
    elif i.islower():
        lower += 1
    else:
        sym += 1


print(f"{upper + lower} Alphabet characters ")
print(f"{digit} digits")
print(f"{sym} symbol")
print(f"{upper} upper case")
print(f"{lower} case")

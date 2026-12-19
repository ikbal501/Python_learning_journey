"""Q1. Accept an integer and Print hello world n times."""

n = int(input("Enter any number: "))

for i in range(1, (n + 1)):
    print("hello world")


"""Q2. Print natural number up to n"""

for i in range(1, (n + 1)):
    print(i)


"""Q3. Reverse for loop. Print n to 1"""

for i in range(n, 0, -1):
    print(i)


"""Q4. Take a number as input and print its table."""

for i in range(n, (n * 10) + 1, n):
    print(i)


"""Q5. Sum up to n terms."""

sum = 0
for i in range(1, (n + 1)):
    sum += i
print(sum)


"""Q6. Factorial of a number."""

factorial = 1
for i in range(1, (n + 1)):
    factorial *= i
print(factorial)


"""Q7. Print the sum of all even & odd numbers in a range
separately."""

sumOd = 0
sumEvn = 0
for i in range(150 + 1):
    if i % 2 == 0:
        sumEvn += i
    else:
        sumOd += i

print(sumEvn)
print(sumOd)


"""Q8. Print all the factors of a number."""

for i in range(1, n + 1):
    if n % i == 0:
        print(i)


"""9. QAccept a number and check if it a perfect number or not.
A number whose sum of factors is equal to the number itself"""

perfectNum = 0
for i in range(1, n):
    if n % i == 0:
        perfectNum += i


if (perfectNum) == n:
    print(f"{n} is a perfect number")
else:
    print(f"{n} is not a perfect number")


"""Q10. Check wether the number is prime or not."""

"""Q11. Reverse a string without using in build functions."""

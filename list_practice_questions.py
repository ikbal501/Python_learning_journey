"@1. Create a list containing 10 numbers."
# Print the largest number.
# Print the smallest number.
# Calculate the sum.
# Calculate the average."

num = [20, 70, 34, 45, 47, 51, 62, 78, 98, 100]

print(max(num))
print(min(num))
print(sum(num))
print(sum(num) / 10)


"@2. Given a list:"

numbers = [10, 20, 30, 40, 50]

# Add 60.
# Remove 20.
# Insert 15 at index 1.
# Reverse the list

numbers.append(60)
print(numbers)

numbers.remove(20)
print(numbers)

numbers.insert(1, 15)
print(numbers)

numbers.reverse()
print(numbers)


"@3. Count how many times each number occurs in given list"

numbers = [10, 20, 10, 30, 20, 40, 10]


def uniq(numbers):
    uniq = []
    for num in numbers:
        if num not in uniq:
            uniq.append(num)

    for num in uniq:
        print(f"{num}: {numbers.count(num)}")


uniq(numbers)


"@4. Create two separate lists"
# One containing even numbers.
# One containing odd numbers.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evenNum = [num for num in numbers if num % 2 == 0]
print(evenNum)

oddNum = [num for num in numbers if num % 2 != 0]
print(oddNum)

"@5. Remove duplicate elements from a list without using set()."

numbers = [10, 20, 10, 30, 20, 40]


def removeDuplicate(numbers):
    newNum = []
    for num in numbers:
        if num not in newNum:
            newNum.append(num)
    return newNum


newNum = removeDuplicate(numbers)
print(newNum)


"@6. Write a function that removes duplicate elements, preserves the original order, and doesn't use set(),"

"without modifying the original list. "

numbers = [10, 20, 10, 30, 20, 40, 10, 50]


def remvDuplicate(numbers):
    copyNum = numbers.copy()
    newNum = []
    for num in copyNum:
        if num not in newNum:
            newNum.append(num)
    return newNum


res = remvDuplicate(numbers)
print(res)
print(numbers)

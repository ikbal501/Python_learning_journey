age = 20
name = "ikbal"

print(f"my name is {name} and age is {age}")  # f string syntax

print("my name is {} and age is {}".format(name, age))  # noqa: UP032
print("my name is %s and my age is %d" % (name, age))  # noqa: UP031


for i in range(3):  # Outer loop
    print(i)
    for j in range(4):
        print(i, j)  # Inner loop
        for k in range(5):
            print(i, j, k)


for i in range(20, 0, -1):
    print(i)

for i in range(-3, -16, -1):
    print(i)

str = "   ikbal ahmed   "

str2 = str.upper()
print(str2)

str3 = str2.lower()
print(str3)

str4 = str.strip()
print(str4)

a = "Hello, World!"
print(a.replace("o", "J"))

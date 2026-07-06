# Simple Multiplication Table

number = int(input("Enter a number: "))

for i in range(1, 13):
    result = number * i
    print(number, "x", i, "=", result)
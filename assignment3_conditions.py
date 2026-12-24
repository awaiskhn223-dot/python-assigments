# Q. 1. Positive, negative or zero (Easy). Take a number as input and print whether it is positive, negative or zero.

num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")







#Q  2. Even or odd (Easy). Take a number as input and print whether it is even or odd.

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")








# 3. Largest of three (Easy). Take three numbers as input and print the largest without using max().
# Input: 12, 45, 30
# Output: Largest: 45

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("Largest:", largest)
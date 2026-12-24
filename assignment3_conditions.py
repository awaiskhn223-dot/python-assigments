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







#Q  4. Grade calculator (Medium). Take marks (0 to 100) as input and print the grade: 90+ A+, 80-89 A, 70-79 B, 60-69 C, 50-59 D, below 50 Fail. Print Invalid marks if the input is outside 0-100.

marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("A+")
elif marks >= 80:
    print("A")
elif marks >= 70:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 50:
    print("D")
else:
    print("Fail")







# Q 5. Leap year (Medium). Take a year as input and print whether it is a leap year. A year is a leap year if it is divisible by 4 and not by 100, or if it is divisible by 400.
# Input: 1900 -> Not a leap year ; Input: 2024 -> Leap year

year = int(input("Enter year: "))

if year % 400 == 0:
    print("Leap year")
elif year % 4 == 0 and year % 100 != 0:
    print("Leap year")
else:
    print("Not a leap year")









#Q 6. Login system (Medium). Store a username admin and password 1234. Take both as input and print Login successful, Wrong password or User not found.

correct_username = "admin"
correct_password = "1234"

username = input("Enter user name: ")
password = input("Enter password: ")

if username != correct_username:
    print("User not found")
elif password != correct_password:
    print("Wrong password")
else:
    print("Login successful")









# Q 7. Electricity bill (Medium). Take units consumed as input. Charge Rs. 10 per unit for the first 100 units, Rs. 15 per unit for the next 100, and Rs. 20 per unit above 200. Print the total bill.
# Input: 250 -> Output: Total bill: Rs. 3500

units = int(input("Enter units: "))

number_hundreds = units // 100
remainder = units % 100

cost = 10
bill = 0

while number_hundreds > 0:
    bill += 100 * cost
    
    if cost < 20:
        cost += 5
        
    number_hundreds -= 1

bill += remainder * cost

print("Total bill: Rs.", bill)












# Q 8. Triangle type (Hard). Take three side lengths as input. First check whether they can form a triangle (the sum of any two sides must be greater than the third). If they can, print Equilateral, Isosceles or Scalene.

a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))

if a + b <= c or a + c <= b or b + c <= a:
    print("Not a triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")











# Q 9. Simple calculator (Hard). Take two numbers and an operator (+, -, *, /, %) as input and print the result. Handle division by zero and an invalid operator with a clear message.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /, %): ")

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 / num2)
elif operator == "%":
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 % num2)
else:
    print("Invalid operator")
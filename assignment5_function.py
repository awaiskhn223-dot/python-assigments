# Q1. Greeting function (Easy). Write greet(name, city="Islamabad") that returns Hello Ali from Islamabad!. Call it once with the default city and once with a different city.
def greet(name, city="Islamabad"):
    return f"Hello {name} from {city}!"

print(greet("Awais"))
print(greet("Awais", "Peshawar"))




#Q2. Area calculator (Easy). Write rectangle_area(length, width) and
# circle_area(radius) that return the area.
# Round the circle area to 2 decimal places.
# circle_area(7) -> 153.94

def rectangle_area(length, width):
    area = length * width
    return area

def circle_area(radius):
    area = 3.1416 * radius * radius
    rounded_area = round(area, 2)
    return rounded_area

print(rectangle_area(5, 4))
print(circle_area(7))






# 3. Prime check (Medium). Write is_prime(n) that returns True or False.
# Use it to print all prime numbers between 1 and 50.

def is_prime(n):
    if n < 2:
        return False

    count = 2
    while count < n:
        if n % count == 0:
            return False
        count = count + 1

    return True

for n in range(1, 51):
    if is_prime(n):
        print(n)










#Q 4. List statistics (Medium). Write get_stats(numbers) that returns
# the minimum, maximum and average of a list as three values.
# Call it and unpack the result.
# get_stats([10, 20, 30, 40]) -> (10, 40, 25.0)

def get_stats(numbers):
    mini = numbers[0]
    maxi = numbers[0]
    total = 0

    for i in numbers:
        if mini > i:
            mini = i
        if maxi < i:
            maxi = i
        total = total + i

    average = total / len(numbers)
    return mini, maxi, average

minimum, maximum, average = get_stats([10, 20, 30, 40])

print(minimum)
print(maximum)
print(average)





#Q5. Temperature converter (Medium). Write celsius_to_fahrenheit(c)
# and fahrenheit_to_celsius(f). Then write convert(value, unit)
# that calls the right function based on unit ("C" or "F").
# convert(100, "C") -> 212.0

def celsius_to_fahrenheit(c):
    f = c * 9 / 5 + 32
    return f

def fahrenheit_to_celsius(f):
    c = (f - 32) * 5 / 9
    return c

def convert(value, unit):
    if unit == "C":
        return celsius_to_fahrenheit(value)
    elif unit == "F":
        return fahrenheit_to_celsius(value)

print(convert(100, "C"))
print(convert(212, "F"))







# Q 6. String utility (Medium). Write count_vowels(text) and
# reverse_words(sentence). The second should reverse the order
# of words, not letters.
# reverse_words("I love Python") -> "Python love I"

def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
            count = count + 1
    return count

def reverse_words(sentence):
    words = sentence.split()
    reversed_words = []
    i = len(words) - 1
    while i >= 0:
        temp = words[i]
        reversed_words.append(temp)
        i = i - 1
    result = " ".join(reversed_words)
    return result

print(count_vowels("I love Python"))
print(reverse_words("I love Python"))










# 7. Grade report (Hard). Write calculate_grade(marks) that returns
# a grade using the rules from Assignment 3, Q4. Then write
# report(students) that takes a dictionary of names and marks and
# prints each student's name, marks and grade, followed by the
# number of students who passed (50 or above).

def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks"

    grades = {90: "A+", 80: "A", 70: "B", 60: "C", 50: "D", 0: "Fail"}

    for number in grades:
        if marks >= number:
            return grades[number]

def report(students):
    passed = 0
    for name in students:
        marks = students[name]
        grade = calculate_grade(marks)
        print(name, marks, grade)
        if marks >= 50:
            passed = passed + 1
    print("Passed:", passed)

students = {"Ali": 85, "Sara": 40, "Ahmed": 70}
report(students)
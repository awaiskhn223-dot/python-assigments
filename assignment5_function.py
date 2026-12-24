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
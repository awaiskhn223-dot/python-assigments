#Q 1. Student profile (Easy). Create a dictionary with the keys name, age, city and course. Print each value, then change city and add a new key batch.

student = {
    "name": "Awais Khan",
    "age": 20,
    "city": "Timergara",
    "course": "Python"
}

print(student["name"])
print(student["age"])
print(student["city"])
print(student["course"])

student["city"] = "Peshawar"
student["batch"] = "batch_1"

print(student)








# Q 2. Safe access (Easy). Given person = {"name": "Ali", "age": 22}, print the value of email using get() so the program shows Not available instead of crashing.

person = {"name": "Ali", "age": 22}

print(person.get("email", "Not available"))






#Q 3. Loop through items (Easy). Given prices = {"apple": 250, "banana": 120, "mango": 300}, print each fruit and its price in the format apple: Rs. 250.

prices = {"apple": 250, "banana": 120, "mango": 300}

for i in prices:
    price = prices[i]
    s = ""
    s += i
    s += ": "
    s += "Rs. "
    s += str(price)
    print(s)
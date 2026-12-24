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
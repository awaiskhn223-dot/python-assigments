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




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








#Q 4. Total bill (Medium). Using the prices dictionary above and cart = {"apple": 2, "mango": 3} (item and quantity), calculate and print the total bill. Output: Total: Rs. 1400

prices = {"apple": 250, "banana": 120, "mango": 300}
cart = {"apple": 2, "mango": 3}

total = 0
for i in prices:
    price = prices[i]
    frequency = cart.get(i, 0)
    total += price * frequency

print("Total: Rs.", total)







# Q  5. Word frequency (Medium). Take a sentence as input and build a dictionary that counts how many times each word appears. Input: the cat and the dog and the bird Output: {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}

sentence = input("Enter sentence: ")
words = sentence.split()

dictionary = {}
for word in words:
    if word not in dictionary:
        dictionary[word] = 1
    else:
        dictionary[word] += 1

print(dictionary)









# Q6. Phone book (Medium). Build a menu-driven phone book with options: 1 Add contact, 2 Search contact, 3 Delete contact, 4 Show all, 5 Exit. Keep running until the user picks Exit.

phonebook = {}

while True:
    print("1 Add contact")
    print("2 Search contact")
    print("3 Delete contact")
    print("4 Show all")
    print("5 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter number: ")
        phonebook[name] = number
        print("Contact added")

    elif choice == "2":
        name = input("Enter name to search: ")
        print(phonebook.get(name, "Not found"))

    elif choice == "3":
        name = input("Enter name to delete: ")
        if name in phonebook:
            del phonebook[name]
            print("Contact deleted")
        else:
            print("Not found")

    elif choice == "4":
        print(phonebook)

    elif choice == "5":
        break

    else:
        print("Invalid choice")







#Q 7. Invert a dictionary (Medium). Swap keys and values of codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}. Output: {'Pakistan': 'PK', 'Saudi Arabia': 'SA', 'UAE': 'AE'}

codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}

dictionary = {}
for i in codes:
    value = codes[i]
    dictionary[value] = i

print(dictionary)








#Q  8. Merge marks (Medium). Merge term1 = {"Math": 80, "English": 70} and term2 = {"Math": 90, "Science": 85}. Where a subject appears in both, keep the sum of both terms. Output: {'Math': 170, 'English': 70, 'Science': 85}

term1 = {"Math": 80, "English": 70}
term2 = {"Math": 90, "Science": 85}

dictionary = {}

for i in term1:
    price = term2.get(i, 0)
    price_item1 = term1[i]
    dictionary[i] = price + price_item1

for i in term2:
    if i not in dictionary:
        dictionary[i] = term2[i]

print(dictionary)








#Q 9. Nested dictionary (Hard). Given the data below, print each student's average, the student with the highest average, and every student who scored below 60 in any subject.
# students = {
#     "Ali": {"Math": 85, "English": 78, "Science": 92},
#     "Sara": {"Math": 95, "English": 88, "Science": 90},
#     "Usman": {"Math": 55, "English": 70, "Science": 65},
# }

students = {
    "Ali": {"Math": 85, "English": 78, "Science": 92},
    "Sara": {"Math": 95, "English": 88, "Science": 90},
    "Usman": {"Math": 55, "English": 70, "Science": 65},
}

dictionary = {}
ans = set()
highest = 0
highest_student = ""

for i in students:
    total = 0
    for j in students[i]:
        marks = students[i][j]
        total += marks
        if marks < 60:
            ans.add(i)
    average = total / len(students[i])
    dictionary[i] = average
    if highest < average:
        highest = average
        highest_student = i

print(dictionary)
print("Highest:", highest_student, highest)
print("Below 60:", ans)
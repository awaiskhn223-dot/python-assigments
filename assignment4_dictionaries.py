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
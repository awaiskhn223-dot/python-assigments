# Q1: Take first and last name, convert to Title Case, print full name

# Take first name from user
first_name = input("Enter your first name: ")
# Convert first name to Title Case
first_name = first_name.title()

# Take last name from user
last_name = input("Enter your last name: ")
# Convert last name to Title Case
last_name = last_name.title()

# Print full name using f-string
print(f"Full Name: {first_name} {last_name}")




# Q2: Print total length and length without spaces

# Take sentence from user
chars = input("Enter a sentence: ")

# Total length including spaces
total_count = len(chars)

# Count spaces in the sentence
spaces = chars.count(" ")

# Length without spaces
without_spaces_count = total_count - spaces

print(f"Total: {total_count}, Without spaces: {without_spaces_count}")




# Q3: Given text = "Saylani Mass IT Training", print the first 7 characters, the last 8 characters, and the whole string reversed using slicing.
text = "Saylani Mass IT Training"

print(text[:7])
print(text[16:])
print(text[::-1])




# 4. Vowel counter (Medium). Take a word as input and count how many vowels (a, e, i, o, u) it has. It should work for both upper and lower case.
s = input("enter the word ")
s = s.lower()

i = 0
count = 0

while i < len(s):
    if s[i] == "a" or s[i] == "e" or s[i] == "i" or s[i] == "o" or s[i] == "u":
        count += 1
    i += 1

print("Vowels:", count)






#Q 5 Palindrome check (Medium). Take a word as input and print whether it is a palindrome. Ignore case.
s = input("enter the word to check palindrome or not ")
word = s.lower()

i = 0
j = len(word) - 1
check = True

while i < j:
    if word[i] != word[j]:
        check = False
    i += 1
    j -= 1

if check == False:
    print(f"{s} is not a palindrome")
else:
    print(f"{s} is a palindrome")





# Q6. Word counter (Medium). Take a sentence as input and print how many words it contains, and the longest word.
# Input: I am learning Python programming
# Output: Words: 5, Longest: programming

sentence = input("Enter sentence: ")
words = sentence.split()

i = 0
s = ""

while i < len(words):
    if len(words[i]) > len(s):
        s = words[i]
    i += 1

print(f"Words: {len(words)}, Longest: {s}")





# Q7: Replace and clean (Easy). Given msg = " I love Java. Java is great! ", remove the extra spaces at both ends and replace every Java with Python.
msg = " I love Java. Java is great! "

msg = msg.strip()
msg = msg.replace("Java", "Python")

print(msg)




# 8. Email username (Medium). Take an email address as input and print the username (before @) and the domain (after @).
s = input("enter the email ")

user_name = ""
ans = []
i = 0

while i < len(s):
    if s[i] == "@":
        ans.append(user_name)
        user_name = ""
    else:
        user_name += s[i]
    i += 1

ans.append(user_name)

print(f"Username: {ans[0]}, Domain: {ans[1]}")








#Q 9 Password strength (Hard). Take a password as input. Print Strong if it is at least 8 characters long and has at least one uppercase letter, one lowercase letter and one digit; otherwise print Weak with the reason.
s = input("enter the password ")
chars = set(s)

has_uppercase = False
i = 65
while i <= 90:
    if chr(i) in chars:
        has_uppercase = True
    i += 1

has_lowercase = False
i = 97
while i <= 122:
    if chr(i) in chars:
        has_lowercase = True
    i += 1

has_digit = False
i = 48
while i <= 57:
    if chr(i) in chars:
        has_digit = True
    i += 1

if len(s) < 8:
    print("Weak: less than 8 characters")
elif has_uppercase == False:
    print("Weak: no uppercase letter")
elif has_lowercase == False:
    print("Weak: no lowercase letter")
elif has_digit == False:
    print("Weak: no digit")
else:
    print("Strong")









# 10. Character frequency (Hard). Take a word as input and print how many times each character appears, without printing any character twice.
s = input("enter the word to count frequency ")

dictionary = {}
for i in s:
    if i not in dictionary:
        dictionary[i] = 1
    else:
        dictionary[i] += 1

chars = set()
ans = ""
for i in s:
    if i not in chars:
        if ans != "":
            ans += ", "
        ans += i
        ans += ": "
        ans += str(dictionary[i])
        chars.add(i)

print(ans)
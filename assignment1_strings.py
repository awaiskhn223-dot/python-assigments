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
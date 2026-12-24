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
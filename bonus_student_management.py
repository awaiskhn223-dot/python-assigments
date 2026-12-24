def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "Fail"

def add_student(students):
    roll = int(input("Enter roll number: "))

    if roll in students:
        print("Roll number already exists.")
        return

    name = input("Enter name: ").strip()
    while name == "":
        print("Name cannot be empty.")
        name = input("Enter name: ").strip()
    name = name.title()

    marks = []
    for i in range(1, 4):
        mark = int(input(f"Enter marks for subject {i}: "))
        while mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            mark = int(input(f"Enter marks for subject {i}: "))
        marks.append(mark)

    average = sum(marks) / len(marks)
    grade = calculate_grade(average)

    students[roll] = {"name": name, "marks": marks, "grade": grade}
    print("Student added successfully.")

def view_all_students(students):
    if students == {}:
        print("No students found.")
        return

    for roll in students:
        name = students[roll]["name"]
        marks = students[roll]["marks"]
        grade = students[roll]["grade"]
        average = sum(marks) / len(marks)

        print(f"Roll: {roll}, Name: {name}, Marks: {marks}, Average: {average:.2f}, Grade: {grade}")

def search_student(students):
    roll = int(input("Enter roll number to search: "))

    if roll not in students:
        print("Student not found.")
        return

    name = students[roll]["name"]
    marks = students[roll]["marks"]
    grade = students[roll]["grade"]
    average = sum(marks) / len(marks)

    print(f"Roll: {roll}, Name: {name}, Marks: {marks}, Average: {average:.2f}, Grade: {grade}")

def update_student(students):
    roll = int(input("Enter roll number to update: "))

    if roll not in students:
        print("Student not found.")
        return

    marks = []
    for i in range(1, 4):
        mark = int(input(f"Enter new marks for subject {i}: "))
        while mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            mark = int(input(f"Enter new marks for subject {i}: "))
        marks.append(mark)

    average = sum(marks) / len(marks)
    grade = calculate_grade(average)

    students[roll]["marks"] = marks
    students[roll]["grade"] = grade
    print("Marks updated successfully.")

def delete_student(students):
    roll = int(input("Enter roll number to delete: "))

    if roll not in students:
        print("Student not found.")
        return

    del students[roll]
    print("Student deleted successfully.")

def show_topper(students):
    if students == {}:
        print("No students found.")
        return

    topper_roll = None
    highest_average = -1

    for roll in students:
        marks = students[roll]["marks"]
        average = sum(marks) / len(marks)

        if average > highest_average:
            highest_average = average
            topper_roll = roll

    name = students[topper_roll]["name"]
    grade = students[topper_roll]["grade"]
    print(f"Topper: Roll: {topper_roll}, Name: {name}, Average: {highest_average:.2f}, Grade: {grade}")

students = {}

while True:
    print("\n--- Student Management System ---")
    print("1. Add a student")
    print("2. View all students")
    print("3. Search a student")
    print("4. Update a student's marks")
    print("5. Delete a student")
    print("6. Show the class topper")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_all_students(students)
    elif choice == "3":
        search_student(students)
    elif choice == "4":
        update_student(students)
    elif choice == "5":
        delete_student(students)
    elif choice == "6":
        show_topper(students)
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Enter 1 to 7.")
        
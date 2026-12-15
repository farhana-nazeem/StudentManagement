students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    students.append({"name": name, "roll": roll})
    print("Student added successfully!")

def display_students():
    print("\nStudent Details:")
    for student in students:
        print(student["roll"], student["name"])

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
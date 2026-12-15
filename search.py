def search_student(students, roll):
    for student in students:
        if student["roll"] == roll:
            print("Student Found:", student)
            return

    print("Student not found")
# Search feature temporarily modified
student_grades = {}

while True:
    print("***Menu***")
    print("1. Add a New Student")
    print("2. Update Student Grade")
    print("3. Display All Student Grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter grade: ")

        if name in student_grades:
            print(f"{name} already exists.")
        else:
            student_grades[name] = grade
            print(f"{name} added successfully.")

    elif choice == "2":
        name = input("Enter student name to update: ")

        if name in student_grades:
            new_grade = input("Enter grade to update: ")
            student_grades[name] = new_grade
            print(f"{name}'s grade updated successfully.")
        else:
            print("Student data not available.")

    elif choice == "3":
        if student_grades:
            print("\nStudent Grades:")
            for name, grade in student_grades.items():
                print(f"{name}: {grade}")
        else:
            print("No student records found.")

    elif choice == "4":
        print("Thank You...")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 4.")
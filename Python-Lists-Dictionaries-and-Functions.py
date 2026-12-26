
students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = int(input("Enter roll number: "))

    marks = []

    for i in range(1, 4):
        mark = float(input(f"Enter marks for subject {i}: "))
        marks.append(mark)

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")


def display_students():
    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        total = sum(student["marks"])
        percentage = total / 3

        print("\nName:", student["name"])
        print("Roll No:", student["roll_no"])
        print("Total Marks:", total)
        print("Percentage:", percentage, "%")

        if all(mark >= 35 for mark in student["marks"]):
            print("Result: Pass")
        else:
            print("Result: Fail")


def find_topper():
    if len(students) == 0:
        print("No student records found.")
        return

    topper = max(students, key=lambda s: sum(s["marks"]))

    print("Topper:", topper["name"])
    print("Total Marks:", sum(topper["marks"]))


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Find Topper")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        find_topper()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")

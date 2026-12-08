
# Student Grade Manager

students = []


# Function 1: Calculate Grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Add Student
def add_student():

    try:
        name = input("Enter student name: ").strip()

        if not name:
            print("Error: Student name cannot be empty.")
            return

        mark = float(input("Enter student mark (0-100): "))

        if mark < 0 or mark > 100:
            print("Error: Marks must be between 0 and 100.")
            return

        # Store student details in dictionary
        student = {
            "name": name,
            "mark": mark,
            "grade": get_grade(mark)
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter a valid number.")


# Display Student Results
def show_results():

    if not students:
        print("\nNo student records available.")
        return

    print("\n--------------------------------------")
    print("          STUDENT RESULTS")
    print("--------------------------------------")

    print(f"{'Name':<15}{'Mark':<10}{'Grade':<10}")
    print("-" * 35)

    for student in students:
        print(
            f"{student['name']:<15}"
            f"{student['mark']:<10.1f}"
            f"{student['grade']:<10}"
        )

    # Calculate marks
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 35)
    print(f"Average : {average:.1f}")
    print(f"Highest : {highest:.1f}")
    print(f"Lowest  : {lowest:.1f}")


# Main Menu
while True:

    print("\n========== STUDENT GRADE MANAGER ==========")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Thank you for using Student Grade Manager!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")

from manager import StudentManager

def menu():
    # Display menu options to the user
    print("\n1. Add Student")
    print("2. Add Grade")
    print("3. View Report")
    print("4. Exit")

def main():
    # Create manager instance (handles all logic)
    manager = StudentManager()

    while True:
        menu()
        choice = input("Choose: ")

        if choice == "1":
            # Add a new student
            student_id = input("ID: ")
            name = input("Name: ")

            if manager.add_student(student_id, name):
                print("Student added")
            else:
                print("Student already exists")

        elif choice == "2":
            # Add a grade for a student
            student_id = input("Student ID: ")
            subject = input("Subject: ")

            try:
                percentage = float(input("Percentage (0 - 100): "))
            except ValueError:
                print("Invalid input")
                continue

            # Feedback for invalid ranges
            if percentage > 100:
                print("Too high, capped at 100")
            elif percentage < 0:
                print("Too low, set to 0")

            if manager.add_grade(student_id, subject, percentage):
                print("Grade added")
            else:
                print("Student not found")

        elif choice == "3":
            # Display all student reports
            report = manager.get_report()

            for r in report:
                print(f"\nID: {r['id']}")
                print(f"Name: {r['name']}")
                print("Subjects & Percentages:")

                for subject, percentage in r["grades"].items():
                    print(f"  {subject}: {percentage}%")

                print(f"Overall GPA: {round(r['gpa'], 2)}")

        elif choice == "4":
            # Exit program
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
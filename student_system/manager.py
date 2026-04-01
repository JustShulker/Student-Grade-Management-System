from models import Student
from storage import load_data, save_data

class StudentManager:
    def __init__(self):
        # Dictionary to store students using ID as key
        self.students = {}

        # Load existing data from file
        self.load_students()

    def load_students(self):
        # Get raw data from storage
        data = load_data()

        # Convert each dictionary into a Student object
        for item in data:
            student = Student.from_dict(item)
            self.students[student.student_id] = student

    def save_students(self):
        # Convert all Student objects into dictionaries
        data = [s.to_dict() for s in self.students.values()]

        # Save to JSON file
        save_data(data)

    def add_student(self, student_id, name):
        # Prevent duplicate student IDs
        if student_id in self.students:
            return False

        # Create and store new student
        self.students[student_id] = Student(student_id, name)
        self.save_students()
        return True

    def add_grade(self, student_id, subject, percentage):
        # Check if student exists
        if student_id not in self.students:
            return False

        # Add grade to the student
        self.students[student_id].add_grade(subject, percentage)
        self.save_students()
        return True

    def get_report(self):
        # Generate report for all students
        report = []

        for student in self.students.values():
            report.append({
                "id": student.student_id,
                "name": student.name,
                "grades": student.grades,
                "gpa": student.calculate_gpa()
            })

        return report
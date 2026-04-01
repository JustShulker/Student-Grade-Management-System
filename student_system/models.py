MAX_GPA = 4.0  # Maximum GPA allowed

class Student:
    def __init__(self, student_id, name):
        # Basic student details
        self.student_id = student_id
        self.name = name

        # Dictionary to store subject: percentage
        self.grades = {}

    def add_grade(self, subject, percentage):
        # Ensure percentage stays within valid bounds (0–100)
        if percentage < 0:
            percentage = 0
        elif percentage > 100:
            percentage = 100

        # Store or update the subject grade
        self.grades[subject] = percentage

    def percentage_to_gpa(self, percentage):
        # Convert percentage into GPA based on grading scale
        if percentage >= 70:
            return 4.0
        elif percentage >= 60:
            return 3.0
        elif percentage >= 50:
            return 2.0
        elif percentage >= 40:
            return 1.0
        else:
            return 0.0

    def calculate_gpa(self):
        # Return 0 if student has no grades
        if not self.grades:
            return 0

        # Convert all percentages to GPA values
        gpas = [self.percentage_to_gpa(p) for p in self.grades.values()]

        # Calculate average GPA
        gpa = sum(gpas) / len(gpas)

        # Ensure GPA stays within valid range
        return max(0, min(gpa, MAX_GPA))

    def to_dict(self):
        # Convert object to dictionary for JSON storage
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grades": self.grades
        }

    @staticmethod
    def from_dict(data):
        # Create a Student object from stored JSON data
        student = Student(data["student_id"], data["name"])
        student.grades = data["grades"]
        return student
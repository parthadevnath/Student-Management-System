class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = {} 

    def add_grade(self, subject, grade):
        """Add a grade for a subject (0-100)."""
        if 0 <= grade <= 100:
            self.__grades[subject] = grade
            print(f"{subject}: {grade} added for {self.name}")
        else:
            print("Error: Grade must be between 0-100!")

    def get_average(self):
        """Return average grade."""
        if not self.__grades:
            return 0
        return sum(self.__grades.values()) / len(self.__grades)

    def get_letter_grade(self):
        """Return letter grade based on average."""
        avg = self.get_average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def show_report(self):
        """Display the report card."""
        print(f"\nReport Card — {self.name} (ID: {self.student_id})")
        for subject, grade in self.__grades.items():
            print(f"{subject:<15} : {grade}")
        print(f"Average        : {self.get_average():.2f}")
        print(f"Letter Grade   : {self.get_letter_grade()}")


class ScholarshipStudent(Student):
    def __init__(self, name, student_id, scholarship):
        super().__init__(name, student_id)
        self.scholarship = scholarship

    def show_report(self):
        """Include scholarship info."""
        super().show_report()
        print(f"Scholarship    : ${self.scholarship}")


def input_student_data():
    """Take input from user for a student."""
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    student_type = input("Is this a scholarship student? (yes/no): ").strip().lower()

    if student_type == "yes":
        scholarship = float(input("Enter scholarship amount: "))
        student = ScholarshipStudent(name, student_id, scholarship)
    else:
        student = Student(name, student_id)

    while True:
        subject = input("Enter subject name (or 'done' to finish): ").strip()
        if subject.lower() == "done":
            break
        try:
            grade = float(input(f"Enter grade for {subject}: "))
            student.add_grade(subject, grade)
        except ValueError:
            print("Invalid input! Please enter a number for grade.")

    return student



def main():
    students = []
    num_students = int(input("How many students do you want to enter? "))

    for _ in range(num_students):
        print("\n Enter student details")
        student = input_student_data()
        students.append(student)

    print("\n All Students Report Cards")
    for student in students:
        student.show_report()


if __name__ == "__main__":
    main()
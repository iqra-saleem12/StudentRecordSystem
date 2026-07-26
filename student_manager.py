import json
from datetime import datetime
from student import Student


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)
                self.students = [Student(**student) for student in data]
        except FileNotFoundError:
            self.students = []

    def save_data(self):
        with open("students.json", "w") as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)

    def add_student(self):
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        marks = float(input("Enter Marks: "))

        student = Student(roll_no, name, age, department, marks)
        self.students.append(student)
        self.save_data()

        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            print("-" * 30)
            print(f"Roll Number: {student.roll_no}")
            print(f"Name: {student.name}")
            print(f"Age: {student.age}")
            print(f"Department: {student.department}")
            print(f"Marks: {student.marks}")

    def search_student(self):
        roll_no = input("Enter Roll Number to search: ")

        for student in self.students:
            if student.roll_no == roll_no:
                print(f"Roll Number: {student.roll_no}")
                print(f"Name: {student.name}")
                print(f"Age: {student.age}")
                print(f"Department: {student.department}")
                print(f"Marks: {student.marks}")
                return

        print("Student not found!")

    def update_student(self):
        roll_no = input("Enter Roll Number to update: ")

        for student in self.students:
            if student.roll_no == roll_no:
                student.name = input("Enter New Name: ")
                student.age = int(input("Enter New Age: "))
                student.department = input("Enter New Department: ")
                student.marks = float(input("Enter New Marks: "))

                self.save_data()
                print("Student record updated successfully!")
                return

        print("Student not found!")

    def delete_student(self):
        roll_no = input("Enter Roll Number to delete: ")

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                self.save_data()
                print("Student record deleted successfully!")
                return

        print("Student not found!")

    def generate_report(self):
        total_students = len(self.students)

        department_count = {}
        highest_student = None

        for student in self.students:
            department_count[student.department] = department_count.get(student.department, 0) + 1

            if highest_student is None or student.marks > highest_student.marks:
                highest_student = student

        with open("report.txt", "w") as file:
            file.write("Student Report\n")
            file.write("=" * 30 + "\n")
            file.write(f"Total Students: {total_students}\n\n")

            file.write("Students in Each Department:\n")
            for dept, count in department_count.items():
                file.write(f"{dept}: {count}\n")

            if highest_student:
                file.write(f"\nHighest Marks: {highest_student.name} ({highest_student.marks})\n")

            file.write(f"\nReport Generated: {datetime.now()}\n")

        print("Report generated successfully!")
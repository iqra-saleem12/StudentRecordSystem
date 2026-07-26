class Student:
    def __init__(self, roll_no, name, age, department, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.department = department
        self.marks = marks

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "age": self.age,
            "department": self.department,
            "marks": self.marks
        }
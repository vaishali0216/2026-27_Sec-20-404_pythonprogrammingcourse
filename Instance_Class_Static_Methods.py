class Student:

    college = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance method
    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)

    # Class method
    @classmethod
    def display_college(cls):
        print("College Name:", cls.college)

    # Static method
    @staticmethod
    def check_marks(marks):
        if marks >= 0 and marks <= 100:
            print("Valid Marks")
        else:
            print("Invalid Marks")


# Create object
s1 = Student("Vaishali", 95)

# Call methods
s1.display()
Student.display_college()
Student.check_marks(s1.marks)
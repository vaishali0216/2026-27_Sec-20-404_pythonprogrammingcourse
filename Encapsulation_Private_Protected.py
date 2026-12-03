class Student:

    def __init__(self, name, marks, roll_no):
        self.name = name              # Public variable
        self._marks = marks           # Protected variable
        self.__roll_no = roll_no      # Private variable

    def display_details(self):
        print("Student Name:", self.name)
        print("Student Marks:", self._marks)
        print("Student Roll Number:", self.__roll_no)


# Create object
s1 = Student("Vaishali", 95, 101)

# Display details
s1.display_details()
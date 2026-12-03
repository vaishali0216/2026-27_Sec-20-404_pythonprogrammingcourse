class Student:
    def __init__(self, name, roll_no, marks):
        self.__name = name
        self.__roll_no = roll_no
        self.__marks = marks

    def get_name(self):
        return self.__name

    def get_roll_no(self):
        return self.__roll_no

    def get_marks(self):
        return self.__marks

    def calculate_total(self):
        return sum(self.__marks)

    def display_details(self):
        print("Student Name:", self.get_name())
        print("Roll Number:", self.get_roll_no())
        print("Marks:", self.get_marks())
        print("Total Marks:", self.calculate_total())


s = Student("Vaishali", 101, [85, 90, 95])

print("STUDENT MANAGEMENT SYSTEM")
s.display_details()
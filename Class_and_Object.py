class Student:

    def get_details(self):
        self.name = input("Enter student name: ")
        self.roll_no = input("Enter roll number: ")
        self.marks = int(input("Enter marks: "))

    def display_details(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)


# Create object
s1 = Student()

# Call methods
s1.get_details()
s1.display_details()
class Student:
    def __init__(self):
        self.__name = ""
        self.__age = 0

    # Setter methods
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    # Getter methods
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age


s = Student()

s.set_name("Vaishali")
s.set_age(18)

print("Student Name:", s.get_name())
print("Student Age:", s.get_age())
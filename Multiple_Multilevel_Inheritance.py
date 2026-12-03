# Multiple Inheritance

class Father:
    def father_name(self):
        print("Father Name: Kumar")


class Mother:
    def mother_name(self):
        print("Mother Name: Siva")


class Child(Father, Mother):
    def child_name(self):
        print("Child Name: Vaishali")


print("Multiple Inheritance:")
c = Child()
c.father_name()
c.mother_name()
c.child_name()


# Multilevel Inheritance

class Person:
    def display_name(self):
        print("Name: Vaishali")


class Student(Person):
    def display_age(self):
        print("Age: 18")


class College(Student):
    def display_course(self):
        print("Course: B.Tech CSE")


print("\nMultilevel Inheritance:")
s = College()
s.display_name()
s.display_age()
s.display_course()
# Full Name: Jay-Anne Bautista
# Section: IV-BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


# Parent class: Person contains attributes and behavior shared by people.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name} and I am {self.age} years old.")


# Student inherits name and age from Person.
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Method overriding: Student provides its own introduction.
    def introduce(self):
        print(
            f"Hi! I am {self.name}, a {self.age}-year-old student. "
            f"My student ID is {self.student_id}, and I am taking {self.course}."
        )


# Teacher inherits name and age from Person.
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Method overriding: Teacher provides a different introduction.
    def introduce(self):
        print(
            f"Good day! I am {self.name}, {self.age} years old. "
            f"My employee ID is {self.employee_id}, and I teach {self.subject}."
        )


def main():
    print("======================================")
    print("   INHERITANCE AND POLYMORPHISM")
    print("======================================")

    # Create objects from the child classes.
    student1 = Student("Ana Cruz", 20, "2026-001", "BS Information Technology")
    student2 = Student("Ben Santos", 21, "2026-002", "BS Information Technology")
    teacher1 = Teacher("Mr. Carlo Reyes", 35, "EMP-101", "Python Programming")

    # Store different child-class objects in one list.
    people = [student1, teacher1, student2]

    # Polymorphism: the same introduce() call produces class-specific output.
    print("\nINTRODUCTIONS")
    print("--------------------------------------")
    for person in people:
        person.introduce()
        print("--------------------------------------")


if __name__ == "__main__":
    main()


# Explanation:
# Inheritance is shown when Student and Teacher receive the common name and age
# attributes from the parent class Person. Both child classes use super().__init__()
# to initialize those inherited attributes. Polymorphism is demonstrated by placing
# Student and Teacher objects in one list and calling introduce() on each object.
# Each class overrides introduce(), so the same method call produces different output.

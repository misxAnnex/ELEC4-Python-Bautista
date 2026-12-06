# Full Name: Jay-Anne Bautista
# Section: IV-BSIT-A
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026


# Subject class stores information about a school subject.
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")


# Student class stores and manages each student's information.
class Student:
    def __init__(self, student_id, name, age, grade, subject):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.__grade = None
        self.set_grade(grade)
        self.subject = subject

    # Getter method: returns the student's private grade.
    def get_grade(self):
        return self.__grade

    # Setter method: accepts only numeric grades from 0 to 100.
    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and not isinstance(new_grade, bool):
            if 0 <= new_grade <= 100:
                self.__grade = new_grade
                return True

        print("Invalid grade! Grade must be a number from 0 to 100.")
        return False

    # Displays the student's information.
    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.get_grade():.2f}")
        print(f"Subject: {self.subject.subject_name}")

    # Updates the student's name and age.
    def update_information(self, new_name, new_age):
        self.name = new_name
        self.age = new_age
        print(f"Information for {self.student_id} has been updated.")


# Section class manages a collection of Student objects.
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Adds a Student object to the section.
    def add_student(self, student):
        self.students.append(student)

    # Displays all students belonging to the section.
    def display_students(self):
        print("\n===================================")
        print(f"       SECTION: {self.section_name}")
        print("===================================")
        print(f"Subject: {self.subject.subject_name}")
        print(f"Total Students: {len(self.students)}")
        print("-----------------------------------")

        for student in self.students:
            student.display_information()
            print("-----------------------------------")


def main():
    # Create a Subject object.
    python_subject = Subject("ELEC4", "Python Programming")

    # Create a Section object.
    section = Section("IV-BSIT A", python_subject)

    # Create at least three Student objects.
    student1 = Student("2026-001", "Ana Cruz", 20, 90, python_subject)
    student2 = Student("2026-002", "Ben Santos", 21, 85, python_subject)
    student3 = Student("2026-003", "Carlo Reyes", 20, 88, python_subject)

    # Add the students to the section.
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display the original student information.
    print("\nSTUDENT RECORDS BEFORE UPDATE")
    section.display_students()

    # Update one student's information.
    print("\nUPDATING STUDENT INFORMATION")
    student2.update_information("Benjamin Santos", 22)

    # Demonstrate the private grade setter and validation.
    print("\nUPDATING STUDENT GRADE")
    student2.set_grade(92)
    print(f"New grade for {student2.name}: {student2.get_grade():.2f}")

    # Demonstrate rejection of an invalid grade.
    print("\nTESTING INVALID GRADE")
    student2.set_grade(105)
    print(f"Current grade remains: {student2.get_grade():.2f}")

    # Display all students after the update.
    print("\nSTUDENT RECORDS AFTER UPDATE")
    section.display_students()


if __name__ == "__main__":
    main()

# Full Name: Jay-Anne Bautista
# Section: IV-BSIT-A
# Activity: P5 - Student Information File System
# Date: December 6, 2026

FILE_NAME = "students.txt"


def load_records():
    """Load student records from the text file."""
    records = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                if len(parts) != 4:
                    print(f"Warning: Skipping an invalid record: {line}")
                    continue

                student_id, full_name, course_section, average_text = parts

                try:
                    average = float(average_text)
                except ValueError:
                    print(f"Warning: Skipping a record with an invalid average: {line}")
                    continue

                records.append({
                    "student_id": student_id,
                    "full_name": full_name,
                    "course_section": course_section,
                    "average": average
                })

    except FileNotFoundError:
        # The file will be created when the first record is saved.
        print("No existing student file found. Starting with an empty record list.")

    return records


def save_records(records):
    """Write all student records to the text file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in records:
            line = (
                f"{student['student_id']}|{student['full_name']}|"
                f"{student['course_section']}|{student['average']:.2f}\n"
            )
            file.write(line)


def get_average():
    """Ask for a valid general average."""
    while True:
        try:
            average = float(input("Enter general average (0-100): "))

            if 0 <= average <= 100:
                return average

            print("Invalid average. Please enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input. Please enter a number, such as 85 or 92.5.")


def add_student(records):
    print("\n--- ADD STUDENT ---")
    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if any(student["student_id"].lower() == student_id.lower() for student in records):
        print("A student with that ID already exists.")
        return

    full_name = input("Enter full name: ").strip()
    course_section = input("Enter course/section: ").strip()

    if not full_name or not course_section:
        print("Full name and course/section cannot be empty.")
        return

    average = get_average()

    records.append({
        "student_id": student_id,
        "full_name": full_name,
        "course_section": course_section,
        "average": average
    })

    save_records(records)
    print("Student record added and saved successfully.")


def display_students(records):
    print("\n--- ALL STUDENT RECORDS ---")

    if not records:
        print("No student records found.")
        return

    print("-" * 76)
    print(f"{'ID':<15}{'FULL NAME':<25}{'COURSE/SECTION':<20}{'AVERAGE':>10}")
    print("-" * 76)

    for student in records:
        print(
            f"{student['student_id']:<15}"
            f"{student['full_name']:<25}"
            f"{student['course_section']:<20}"
            f"{student['average']:>10.2f}"
        )

    print("-" * 76)
    print(f"Total students: {len(records)}")


def search_student(records):
    print("\n--- SEARCH STUDENT ---")
    student_id = input("Enter student ID to search: ").strip()

    for student in records:
        if student["student_id"].lower() == student_id.lower():
            print("\nStudent record found:")
            print(f"Student ID:     {student['student_id']}")
            print(f"Full Name:      {student['full_name']}")
            print(f"Course/Section: {student['course_section']}")
            print(f"General Average:{student['average']:.2f}")
            return

    print("No student found with that ID.")


def update_student(records):
    print("\n--- UPDATE STUDENT ---")
    student_id = input("Enter student ID to update: ").strip()

    for student in records:
        if student["student_id"].lower() == student_id.lower():
            print("Leave a field blank to keep its current value.")

            new_name = input(f"Full name [{student['full_name']}]: ").strip()
            new_course = input(
                f"Course/section [{student['course_section']}]: "
            ).strip()

            if new_name:
                student["full_name"] = new_name

            if new_course:
                student["course_section"] = new_course

            while True:
                average_text = input(
                    f"General average [{student['average']:.2f}] (blank to keep): "
                ).strip()

                if not average_text:
                    break

                try:
                    new_average = float(average_text)

                    if 0 <= new_average <= 100:
                        student["average"] = new_average
                        break

                    print("Invalid average. Please enter a value from 0 to 100.")

                except ValueError:
                    print("Invalid input. Please enter a number.")

            save_records(records)
            print("Student record updated and saved successfully.")
            return

    print("No student found with that ID.")


def main():
    # Load saved records when the program starts.
    students = load_records()

    while True:
        print("\n========== STUDENT INFORMATION SYSTEM ==========")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break
        else:
            print("Invalid menu choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()

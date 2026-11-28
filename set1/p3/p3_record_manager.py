
# p3_record_manager.py
# A menu-driven program for managing student names.


# Store student names in a set to prevent duplicates
student_names = set()


# Function 1: Add a student
def add_student():
    student_name = input("Enter student name: ").strip()

    if not student_name:
        print("Student name cannot be empty.")
        return

    # Convert names to lowercase for duplicate checking
    existing_names = {name.lower() for name in student_names}

    if student_name.lower() in existing_names:
        print("This student is already in the records!")
    else:
        student_names.add(student_name.title())
        print(f"{student_name.title()} successfully added!")


# Function 2: Remove a student
def remove_student():
    student_name = input("Enter student name to remove: ").strip()

    # Find the actual stored name regardless of capitalization
    for name in student_names:
        if name.lower() == student_name.lower():
            student_names.remove(name)
            print(f"{name} successfully removed!")
            return

    print("Student not found!")


# Function 3: Search for a student
def search_student():
    search_name = input("Enter name to search: ").strip().lower()

    if not search_name:
        print("Please enter a name to search.")
        return

    # Search using partial name matching
    matching_students = [
        name for name in student_names
        if search_name in name.lower()
    ]

    if matching_students:
        print("\nSearch Results:")
        for number, name in enumerate(sorted(matching_students), start=1):
            print(f"{number}. {name}")
    else:
        print("No matching student found.")


# Function 4: Display all students
def display_students():
    if not student_names:
        print("\nNo students in the records.")
        return

    # Sort names alphabetically before displaying
    sorted_students = sorted(student_names)

    print("\n========== STUDENT RECORDS ==========")

    for number, name in enumerate(sorted_students, start=1):
        print(f"{number}. {name}")

    print("-------------------------------------")
    print(f"Total Students: {len(student_names)}")
    print("=====================================")


# Main function: Display the menu and handle user choices
def main():
    while True:
        print("\n====== STUDENT RECORD MANAGER ======")
        print("[1] Add Student")
        print("[2] Remove Student")
        print("[3] Search Student")
        print("[4] Display All Students")
        print("[5] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            remove_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("\nThank you for using Student Record Manager!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()


# Difference between a List and a Set:
# A list stores multiple items in order and allows duplicate values.
# A set stores unique items and automatically prevents duplicates.
# In this program, a set is used to store student names to avoid duplicate entries.
# A list is used to temporarily store matching search results before displaying them.

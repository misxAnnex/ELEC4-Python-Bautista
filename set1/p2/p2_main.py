
# p2_main.py
# This program accepts student grades and uses functions from student_utils.py.

# Import style 1: Import the entire custom module
import student_utils

# Import style 2: Import one function directly from the custom module
from student_utils import calculate_average

# Import a built-in module to get the current date and time
from datetime import datetime


# Ask the user to enter grades and check that each grade is valid
def get_student_grades():
    student_grades = []

    # Make sure the number of grades is a positive whole number
    while True:
        try:
            number_of_grades = int(input("How many grades do you want to enter? "))

            if number_of_grades > 0:
                break

            print("Please enter a number greater than 0.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    # Collect each grade and validate its value
    for grade_number in range(number_of_grades):
        while True:
            try:
                grade = float(input(f"Enter grade {grade_number + 1} (0-100): "))

                if 0 <= grade <= 100:
                    student_grades.append(grade)
                    break

                print("Invalid grade! Enter a number from 0 to 100.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    return student_grades


# Generate and display the student's grade report
def display_grade_report(student_grades):
    # Use the directly imported function to calculate the average
    average_grade = calculate_average(student_grades)

    # Use the other functions through the imported module
    highest_grade = student_utils.get_highest_grade(student_grades)
    lowest_grade = student_utils.get_lowest_grade(student_grades)
    pass_fail_status = student_utils.determine_pass_fail(student_grades)

    # Get the date and time when the report is created
    report_date_time = datetime.now()

    print("\n========== STUDENT GRADE REPORT ==========")
    print(f"Grades: {student_grades}")
    print(f"Average Grade: {average_grade:.2f}")
    print(f"Highest Grade: {highest_grade:g}")
    print(f"Lowest Grade: {lowest_grade:g}")
    print(f"Status: {pass_fail_status}")
    print(f"Report Generated: {report_date_time.strftime('%Y-%m-%d %I:%M:%S %p')}")
    print("===========================================")


# Main function controls the program flow
def main():
    print("===== STUDENT GRADE CALCULATOR =====")

    student_grades = get_student_grades()
    display_grade_report(student_grades)


# Run the main program only when this file is executed directly
if __name__ == "__main__":
    main()


# p1_grade_calculator.py

# Function 1: Accept student's grades
def input_grades():
    grades = []

    while True:
        try:
            number = int(input("How many grades do you want to enter? "))

            if number <= 0:
                print("Please enter a number greater than 0.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    for i in range(number):
        while True:
            try:
                grade = float(input(f"Enter grade {i + 1} (0-100): "))

                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Grade must be between 0 and 100.")

            except ValueError:
                print("Invalid input! Please enter a valid number.")

    return grades


# Function 2: Compute the average
def compute_average(grades):
    return sum(grades) / len(grades)


# Function 3: Get the highest grade
def get_highest(grades):
    return max(grades)


# Function 4: Get the lowest grade
def get_lowest(grades):
    return min(grades)


# Function 5: Determine pass or fail
def get_status(grades):
    if compute_average(grades) >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Function 6: Display results
def display_results(grades):
    if not grades:
        print("\nNo grades available. Please enter grades first.")
        return

    print("\n========== GRADE RESULTS ==========")
    print(f"Grades: {grades}")
    print(f"Average Grade: {compute_average(grades):.2f}")
    print(f"Highest Grade: {get_highest(grades)}")
    print(f"Lowest Grade: {get_lowest(grades)}")
    print(f"Status: {get_status(grades)}")
    print("===================================")


# Main program
def main():
    grades = []

    while True:
        print("\n====== GRADE CALCULATOR ======")
        print("[1] Enter Student Grades")
        print("[2] View Grade Results")
        print("[3] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            grades = input_grades()
            print("\nGrades successfully entered!")

        elif choice == "2":
            display_results(grades)

        elif choice == "3":
            print("\nThank you for using the Grade Calculator!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()


# Difference between Local and Global Variables:
# A local variable is declared inside a function and can only be
# used within that function. For example, the variable 'grades'
# inside input_grades() is local to that function. A global variable
# is declared outside all functions and can be accessed throughout
# the program. In this program, there are no global variables because
# the grades variable is created inside main() and passed to other
# functions as a parameter.

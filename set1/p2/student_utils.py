
# Calculate the average of all grades
def calculate_average(grades):
    total_grades = sum(grades)
    number_of_grades = len(grades)

    return total_grades / number_of_grades


# Check if the student's average is passing or failing
def determine_pass_fail(grades):
    average = calculate_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


# Find the highest grade
def get_highest_grade(grades):
    return max(grades)


# Find the lowest grade
def get_lowest_grade(grades):
    return min(grades)


# This part runs only when the module is executed directly
if __name__ == "__main__":
    print("Student Utilities Module")

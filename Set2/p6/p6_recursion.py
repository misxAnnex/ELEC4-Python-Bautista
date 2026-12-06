# Name: JAY-ANNE BAUTISTA
# Section: IV-BSIT-A
# Activity: P6 - Recursion Toolkit
# Date: December 6, 2026

# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Base case: If n is 0, return 0; if n is 1, return 1.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: If the list is empty, the target is not present.
# Recursive call: Check the remaining list after examining the first item.
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def display_menu():
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Search an Item")
    print("5. Exit")


def get_non_negative_integer(prompt):
    while True:
        try:
            number = int(input(prompt))
            if number < 0:
                print("Please enter a non-negative whole number.")
            else:
                return number
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def run_program():
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            number = get_non_negative_integer("Enter a number: ")
            print(f"Factorial of {number} = {factorial(number)}")

        elif choice == "2":
            number = get_non_negative_integer("How many Fibonacci terms? ")
            if number == 0:
                print("There are no terms to display.")
            else:
                # Display the first n terms using the recursive function.
                terms = [fibonacci(index) for index in range(number)]
                print(f"First {number} Fibonacci terms: {terms}")
                print(f"Fibonacci number at position {number - 1} = {fibonacci(number - 1)}")

        elif choice == "3":
            number = get_non_negative_integer("Enter a number: ")
            print(f"Sum from 1 to {number} = {sum_numbers(number)}")

        elif choice == "4":
            raw_items = input("Enter list items separated by commas: ")
            items = [item.strip() for item in raw_items.split(",")]
            target = input("Enter the item to search for: ").strip()

            if search(items, target):
                print(f'"{target}" was found in the list.')
            else:
                print(f'"{target}" was not found in the list.')

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


if __name__ == "__main__":
    run_program()

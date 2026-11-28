
# p4_exceptions.py
# A menu-driven program that demonstrates exception handling.


# Function 1: Divide two numbers
def divide_numbers():
    try:
        # Ask the user to enter two numbers
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))

        # Perform division
        result = first_number / second_number

    except ValueError:
        # Handle inputs that are not valid numbers
        print("Invalid input! Please enter numeric values.")

    except ZeroDivisionError:
        # Handle division by zero
        print("Error! You cannot divide a number by zero.")

    else:
        # This runs only when no exception occurs
        print(f"Result: {result}")

    finally:
        # This always runs whether an error occurs or not
        print("Division operation completed.")


# Function 2: Open and read a file
def open_file():
    try:
        # Ask for the name of the file
        file_name = input("Enter the file name: ")

        # Open the file in read mode
        with open(file_name, "r") as file:
            file_contents = file.read()

    except FileNotFoundError:
        # Handle files that do not exist
        print("Error! The requested file was not found.")

    except PermissionError:
        # Handle files that cannot be accessed
        print("Error! You do not have permission to open this file.")

    except OSError:
        # Handle other file-related errors
        print("Error! The file could not be opened.")

    else:
        # Display the contents if the file opens successfully
        print("\n========== FILE CONTENTS ==========")
        print(file_contents)
        print("===================================")

    finally:
        # This runs whether the file opens successfully or not
        print("File operation completed.")


# Function 3: Display the menu
def display_menu():
    print("\n====== SAFE MENU PROGRAM ======")
    print("[1] Divide Two Numbers")
    print("[2] Open a File")
    print("[3] Exit")


# Main function: Controls the program
def main():
    while True:
        display_menu()

        try:
            menu_choice = input("Enter your choice: ")

            if menu_choice == "1":
                divide_numbers()

            elif menu_choice == "2":
                open_file()

            elif menu_choice == "3":
                print("\nThank you for using the Safe Menu Program!")
                break

            else:
                # Handle invalid menu selections
                print("Invalid choice! Please select 1, 2, or 3.")

        except KeyboardInterrupt:
            # Handle Ctrl+C without an unhandled interruption
            print("\nProgram interrupted by the user.")
            break

        except Exception as error:
            # Handle unexpected errors to prevent an abrupt crash
            print(f"An unexpected error occurred: {error}")


# Run the main program
if __name__ == "__main__":
    main()

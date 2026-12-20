# ==========================================
# PYTHON PROGRAMMING TUTORIAL
# ==========================================


# MAIN MENU
def main():
    # while True makes the main menu repeat continuously
    while True:

        # Displays the title and menu options
        print("\n======================================")
        print("\tPYTHON PROGRAMMING TUTORIAL")
        print("======================================")
        print("[1] Output Display")
        print("[2] Variable")
        print("[3] Mathematics Operations")
        print("[4] Conditional Statements")
        print("[5] Looping")
        print("[6] List Operations")
        print("[7] Exit Program")
        print("======================================")

        # input() gets the user's choice
        # int() converts the input into an integer
        select = int(input("Enter your choice: "))

        # if and elif check the user's selected option
        if select == 1:
            output_system()  # Opens Output Display

        elif select == 2:
            variable_system()  # Opens Variables

        elif select == 3:
            arithmetic_system()  # Opens Mathematics Operations

        elif select == 4:
            conditional_system()  # Opens Conditional Statements

        elif select == 5:
            looping_system()  # Opens Looping Structures

        elif select == 6:
            list_system()  # Opens List Operations

        elif select == 7:
            # Displays a thank-you message
            print("\nThank you for using Python Programming Tutorial!")

            # break stops the main menu loop
            break

        else:
            # Displays a message if the choice is invalid
            print("Invalid selection!")


# ==========================================
# MENU DESIGNS
# These functions display the submenu options.
# ==========================================

# OUTPUT DISPLAY MENU
def output_menu():
    print("\n======= OUTPUT DISPLAY =======")
    print("1. Welcome Message")
    print("2. Display Name")
    print("3. Display Favorite Hobby")
    print("4. Return to Main Menu")


# VARIABLES MENU
def variable_menu():
    print("\n======= VARIABLES =======")
    print("1. String Variable")
    print("2. Integer Variable")
    print("3. Float Variable")
    print("4. Multiple Variables")
    print("5. Back To Menu")


# ARITHMETIC OPERATIONS MENU
def arithmetic_menu():
    print("\n======= ARITHMETIC OPERATIONS =======")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Return to Main Menu")


# CONDITIONAL STATEMENTS MENU
def conditional_menu():
    print("\n======= CONDITIONAL STATEMENTS =======")
    print("1. Age Verification")
    print("2. Grade Evaluation")
    print("3. Positive or Negative")
    print("4. Return to Main Menu")


# LOOPING STRUCTURES MENU
def looping_menu():
    print("\n======= LOOPING STRUCTURES =======")
    print("1. Counting Using For Loop")
    print("2. Counting Using While Loop")
    print("3. Asterisk Pyramid (*)")
    print("4. Return to Main Menu")


# LIST OPERATIONS MENU
def list_menu():
    print("\n======= LIST OPERATIONS =======")
    print("1. Display Animals")
    print("2. Add an Animal")
    print("3. Delete an Animal")
    print("4. Return to Main Menu")


# ==========================================
# 1. OUTPUT DISPLAY
# ==========================================

def output_system():

    # Repeats the Output Display submenu
    while True:

        # Calls the function that displays the menu
        output_menu()

        # Gets the user's selected option
        select = int(input("Enter choice: "))

        # OPTION 1: WELCOME MESSAGE
        if select == 1:

            # print() displays text on the screen
            print("\nHello! Welcome to my Python Menu.")

        # OPTION 2: DISPLAY NAME
        elif select == 2:

            # fullname is a variable that stores a string
            fullname = "John Meynard B. Malijana"

            # Displays the value stored in fullname
            print("My Name is", fullname)

        # OPTION 3: DISPLAY FAVORITE HOBBY
        elif select == 3:

            # hobby stores the user's favorite activity
            hobby = "Playing Volleyball"

            # Displays the value stored in hobby
            print("My Favorite Hobby is", hobby)

        # OPTION 4: RETURN TO MAIN MENU
        elif select == 4:

            # break exits the current submenu loop
            break

        else:
            # Displays an error message for an invalid choice
            print("Invalid choice!")


# ==========================================
# 2. VARIABLES
# ==========================================

def variable_system():

    # Repeats the Variables submenu
    while True:

        # Displays the Variables menu
        variable_menu()

        # Gets the user's selected option
        option = int(input("Select: "))

        # OPTION 1: STRING VARIABLE
        if option == 1:

            # A string variable stores text
            city_name = "Lucena City"

            # Displays the variable's value
            print("\nCity:", city_name)

            # type() identifies the variable's data type
            print("Data Type:", type(city_name))

        # OPTION 2: INTEGER VARIABLE
        elif option == 2:

            # An integer variable stores a whole number
            student_age = 18

            print("\nAge:", student_age)

            # Shows that student_age is an integer
            print("Data Type:", type(student_age))

        # OPTION 3: FLOAT VARIABLE
        elif option == 3:

            # A float variable stores a decimal number
            product_price = 99.50

            print("\nPrice:", product_price)

            # Shows that product_price is a float
            print("Data Type:", type(product_price))

        # OPTION 4: MULTIPLE VARIABLES
        elif option == 4:

            # Creates three variables with different data types
            student_name = "John Meynard"  # String
            student_year = 1               # Integer
            student_grade = 90.5           # Float

            # Displays all three variables
            print("\nStudent Name:", student_name)
            print("Year Level:", student_year)
            print("Grade:", student_grade)

        # OPTION 5: RETURN TO MAIN MENU
        elif option == 5:

            # Exits the Variables submenu
            break

        else:
            print("Invalid option!")


# ==========================================
# 3. MATHEMATICS OPERATIONS
# ==========================================

def arithmetic_system():

    # Repeats the Arithmetic Operations submenu
    while True:

        # Displays the arithmetic menu
        arithmetic_menu()

        # Gets the user's selected operation
        select = int(input("Enter choice: "))

        # Assigns two numbers for mathematical operations
        num_one = 100
        num_two = 20

        # OPTION 1: ADDITION
        if select == 1:

            # + adds the two numbers
            print("Sum:", num_one + num_two)

        # OPTION 2: SUBTRACTION
        elif select == 2:

            # - subtracts the second number from the first
            print("Difference:", num_one - num_two)

        # OPTION 3: MULTIPLICATION
        elif select == 3:

            # * multiplies the two numbers
            print("Product:", num_one * num_two)

        # OPTION 4: DIVISION
        elif select == 4:

            # / divides the first number by the second
            print("Quotient:", num_one / num_two)

        # OPTION 5: RETURN TO MAIN MENU
        elif select == 5:

            # Exits the Arithmetic Operations submenu
            break

        else:
            print("Invalid choice!")


# ==========================================
# 4. CONDITIONAL STATEMENTS
# ==========================================

def conditional_system():

    # Repeats the Conditional Statements submenu
    while True:

        # Displays the Conditional Statements menu
        conditional_menu()

        # Gets the user's selected option
        select = int(input("Enter choice: "))

        # OPTION 1: AGE VERIFICATION
        if select == 1:

            # Asks the user to enter their age
            age_check = int(input("Enter Your Age: "))

            # Checks if the age is 18 or above
            if age_check >= 18:
                print("Access Granted!")

            # Runs if the age is below 18
            else:
                print("Access Denied!")

        # OPTION 2: GRADE EVALUATION
        elif select == 2:

            # Asks the user to enter their grade
            final_grade = int(input("Enter Your Grade: "))

            # Checks if the grade is 90 or higher
            if final_grade >= 90:
                print("Outstanding Performance!")

            # Checks if the grade is at least 75
            elif final_grade >= 75:
                print("Congratulations! You Passed.")

            # Runs if the grade is below 75
            else:
                print("You Failed.")

        # OPTION 3: POSITIVE OR NEGATIVE
        elif select == 3:

            # Asks the user to enter a number
            value = int(input("Enter a Number: "))

            # Checks if the number is greater than zero
            if value > 0:
                print("Positive Number")

            # Checks if the number is less than zero
            elif value < 0:
                print("Negative Number")

            # Runs if the number is exactly zero
            else:
                print("Zero")

        # OPTION 4: RETURN TO MAIN MENU
        elif select == 4:

            # Exits the Conditional Statements submenu
            break

        else:
            print("Invalid choice!")


# ==========================================
# 5. LOOPING STRUCTURES
# ==========================================

def looping_system():

    # Repeats the Looping Structures submenu
    while True:

        # Displays the Looping menu
        looping_menu()

        # Gets the user's selected option
        select = int(input("Enter choice: "))

        # OPTION 1: COUNTING USING FOR LOOP
        if select == 1:

            # range(1, 6) generates numbers from 1 to 5
            # index stores each number during the loop
            for index in range(1, 6):

                # Displays the current number
                print("Step:", index)

        # OPTION 2: COUNTING USING WHILE LOOP
        elif select == 2:

            # Sets the starting countdown number to 5
            start = 5

            # Repeats while start is greater than or equal to 1
            while start >= 1:

                # Displays the current countdown number
                print("Countdown:", start)

                # Decreases start by 1 after each repetition
                start -= 1

        # OPTION 3: ASTERISK PYRAMID
        elif select == 3:

            # Asks the user to enter the pyramid height
            rows = int(input("Enter pyramid height: "))

            # Repeats based on the number of rows entered
            for level in range(1, rows + 1):

                # Creates spaces to center the pyramid
                # Creates stars using an odd number pattern
                # + combines the spaces and stars
                print(" " * (rows - level) + "*" * (2 * level - 1))

        # OPTION 4: RETURN TO MAIN MENU
        elif select == 4:

            # Exits the Looping Structures submenu
            break

        else:
            print("Invalid choice!")


# ==========================================
# 6. LIST OPERATIONS
# ==========================================

def list_system():

    # Creates a list containing four animal names
    animals = ["Dog", "Cat", "Rabbit", "Camel"]

    # Repeats the List Operations submenu
    while True:

        # Displays the List Operations menu
        list_menu()

        # Gets the user's selected option
        select = int(input("Enter choice: "))

        # OPTION 1: DISPLAY ANIMALS
        if select == 1:

            # Displays all items in the animals list
            print("Animal List:", animals)

        # OPTION 2: ADD AN ANIMAL
        elif select == 2:

            # Asks the user to enter an animal name
            animal_add = input("Enter animal name: ")

            # append() adds the new animal to the end of the list
            animals.append(animal_add)

            # Displays a success message
            print("Animal Added Successfully!")

        # OPTION 3: DELETE AN ANIMAL
        elif select == 3:

            # Asks the user which animal they want to delete
            animal_delete = input("Enter animal to delete: ")

            # Checks if the animal exists in the list
            if animal_delete in animals:

                # remove() deletes the selected animal
                animals.remove(animal_delete)

                print("Animal Deleted Successfully!")

            # Runs if the animal is not found
            else:
                print("Animal Not Found!")

        # OPTION 4: RETURN TO MAIN MENU
        elif select == 4:

            # Exits the List Operations submenu
            break

        else:
            print("Invalid choice!")


# ==========================================
# START PROGRAM
# ==========================================

# Calls the main() function to start the program
main()

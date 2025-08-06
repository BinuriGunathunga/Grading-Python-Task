while True:
    marks_input = input("Enter your marks (0 to 100): ")

    if marks_input.isdigit():
        marks = int(marks_input)

        if 0 <= marks <= 100:
            if marks >= 75:
                print("Your grade is: A")
            elif marks >= 65:
                print("Your grade is: B")
            elif marks >= 55:
                print("Your grade is: C")
            elif marks >= 35:
                print("Your grade is: S")
            else:
                print("Your grade is: F")
            break
        else:
            print("Please enter marks between 0 and 100.")
    else:
        print("Invalid input. Please enter numbers only.")

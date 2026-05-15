#check the age entered by the user is correct or not. If there is some error in the value of age entered. And check that the age entered by the user is even or odd.
try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative.")
    elif age % 2 == 0:
        print("Your age is even.")
    else:
        print("Your age is odd.")
except ValueError as e:
    print("Invalid input. Please enter a valid age.")
    print("Error details:", e)
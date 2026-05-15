text=str(input("enter a string: "))
print("the string is: ",text)
print("the length of the string is: ",len(text))
print("the string in uppercase is: ",text.upper())
print("the string in lowercase is: ",text.lower())
reversed_text=text[::-1]
print("the reversed string is: ",reversed_text)
text+=" World"
print("the updated string is: ",text)
print("the string starts with 'Hello': ",text.startswith("Hello"))
print("the string ends with 'World': ",text.endswith("World"))
print("the string contains 'lo Wo': ", "lo Wo" in text)
# --- IGNORE ---
print("the string after replacing 'Hello' with 'Hi': ",text.replace("Hello","Hi"))
print("the string after removing spaces: ",text.replace(" ",""))
#operation
A=10
B=5
C=A+B
print("The sum of A and B is: ",C)
D=A-B
print("The difference of A and B is: ",D)
E=A*B
print("The product of A and B is: ",E)
F=A/B
print("The quotient of A and B is: ",F)
g=A%B
print("The remainder of A divided by B is: ",g)
if A > B:
    print("A is greater than B")
elif A < B:
    print("A is smaller than B")
else:
    print("A is equal to B")
sunrise_time = "6:00 AM"
sunset_time = "6:00 PM"
print("The sunrise time is: ", sunrise_time)
print("The sunset time is: ", sunset_time)
sunny=input("Is it sunny today? (yes/no): ")
temperature=int(input("Enter the temperature in degrees Celsius: "))
if sunny.lower() == "yes" and temperature > 25:
    print("It's a great day to go outside and enjoy the sunshine.")
elif sunny.lower() == "no" and temperature < 20:
    print("It's a good day to stay indoors and read a book.")
else:
    print("It's a moderate day. You can do either activity.")
ch=input("Enter a character: ")
if ((ch >= 'a' and ch <= 'z') or (ch >= 'A' and ch <= 'Z')):
    print("The character is a letter.")
else:
    print("The character is not a letter.")
    if ch.isdigit():
        print("The character is a digit.")
    else:
        print("The character is a special character.")
character=input("Enter a character: ")
anime=input("Enter your favorite anime: ")
print(f"The character {character} is from the anime {anime}.")

a=int (input("enter a number for a: "))
b=int (input("enter a number for b: "))
c=int (input("enter a number for c: "))
if a > b and a > c:
    print("a is the greatest number")
elif b > a and b > c:
    print("b is the greatest number")
else:
    print("c is the greatest number")

x=int (input("Enter a number for x: "))
y=int (input("Enter a number for y: "))
z=int (input("Enter a number for z: "))
B=int (input("Enter a number for B: "))
result = x + y * z / B
print("The result is:", result)
name=input("Enter your name: ")
age=int (input("Enter your age: "))
print("Hello,", name, "you are", age, "years old.")

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c=int(input("Enter the third number: "))
d=int(input("Enter the distance in kilometers: "))
total_time = a + b + c
average_speed = d / total_time
print("The average speed is:", average_speed, "km/h")
if average_speed > 60:
    print("The average speed is above the speed limit.")
else:
    print("The average speed is within the speed limit.")
#Write a program to select a ride according to your preference. The ride is divided into two major categories: 1. Bike 2. Car And further, bikes and cars are divided into 2 subcategories. To give the user better selection options.
print("Welcome to Ride is Fun!")
print("Please select a category:")
print("1. Bike")
print("2. Car")
category = int(input("Enter your choice (1 or 2): "))
if category == 1:
    print("You selected Bike. Please select a type:")
    print("1. Mountain Bike")
    print("2. Road Bike")
    bike_type = int(input("Enter your choice (1 or 2): "))
    if bike_type == 1:
        print("You selected Mountain Bike.")
    elif bike_type == 2:
        print("You selected Road Bike.")
    else:
        print("Invalid choice for bike type.")
elif category == 2:
    print("You selected Car. Please select a type:")
    print("1. Sedan")
    print("2. SUV")
    car_type = int(input("Enter your choice (1 or 2): "))
    if car_type == 1:
        print("You selected Sedan.")
    elif car_type == 2:
        print("You selected SUV.")
    else:
        print("Invalid choice for car type.")
else:
    print("Invalid choice for category.")
#Write a program to check whether the student can take an exam or not. Students will be allowed only in two conditions: If they have a medical cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. If No, then check attendance If attendance is above 75, then allowed; otherwise, not allowed.
marrdic = input("Do you have a medical cause? (Y/N): ")
if marrdic == 'Y': 
    print("You are allowed to take the exam.")
else:
    attendance = float(input("What is your attendance percentage? "))
    if attendance > 75:
        print("You are allowed to take the exam.")
    else:
        print("You are not allowed to take the exam.")
#Write a program to calculate the electricity bill. The bill is calculated by checking the number of units consumed. Suppose the user is consuming less than 50 units. The per-unit cost will be 2.60, and the tax on that bill will be 25. If a user is consuming more than 50 but less than 100. Then the per-unit cost will be 3.25, and the tax on that bill will be 35 If the user is coming more than 100 and less than 200. Then the per-unit cost will be 5.26, and the tax will be 45 And above 200, the cost of the unit is 8.45, and the tax is 75.
units = float(input("Enter the number of units consumed: ")) 
if units < 50:
    cost_per_unit = 2.60
    tax = 25
elif 50 <= units < 100:
    cost_per_unit = 3.25
    tax = 35
elif 100 <= units < 200:
    cost_per_unit = 5.26
    tax = 45
else:
    cost_per_unit = 8.45
    tax = 75
bill_amount = (units * cost_per_unit) + tax
print(f"Your electricity bill is: {bill_amount:.2f}")
#Write a program to check the age entered by the user is between 10 to 20 years or not?
age = int(input("Enter your age: "))
if 10 <= age <= 20:
    print("Your age is between 10 and 20.")
else:
    print("Your age is not between 10 and 20.")
n=int(input("enter a number:"))
for i in range(n,0,-1):
    print(i)
n=int(input("enter a number"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)
S=input("enter a word")
s2=""
for i in S:
    s2 =i + s2
print(s2)
base=int(input("enter the base"))
exp=int (input("enter exp"))
result=1
for i in range(exp):
    result=result *base
print(result)
N= int(input("enter an number"))
sum=0
i=1
while i<=N:
    sum=sum+i
    i=i+1
print("the sum of first",N,"natural numbers is",sum)
i=0
while i<=0:
    print("Hello, World!")
    break
# Check if a number is an Armstrong number
num = int(input("Enter a number: "))
sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10
if num == sum:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
    # how many total digits are in a number entered by the user?
num = int(input("Enter a number: "))
count = 0
while num > 0:
    num //= 10
    count += 1
print("The total number of digits in the entered number is:", count)
# What is the product of the middle digits of a number?
num = int(input("Enter a number: "))
num_str = str(num)
length = len(num_str)
if length % 2 == 1:
    middle_index = length // 2
    product = int(num_str[middle_index])
else:
    middle_index1 = length // 2 - 1
    middle_index2 = length // 2
    product = int(num_str[middle_index1]) * int(num_str[middle_index2])
print(f"The product of the middle digits of {num} is {product}.")
# Is this a Prime Number?
lower=int(input("Enter a number: "))
higher=int(input("Enter another number: "))
for num in range(lower, higher + 1):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num, "is a prime number")
 # how many times a character is repeated in a word?
word = input("Enter a word: ")
character = input("Enter a character to count: ")
i=0
count = 0 
while i < len(word):
    if word[i] == character:
        count += 1
    i += 1
print(f"The character '{character}' appears {count} times in the word '{word}'.")
#decimal number into a binary number?
decimal = int(input("Enter a decimal number: "))
binary = bin(decimal)[2:]  # Remove the '0b' prefix
print(f"The binary representation of {decimal} is {binary}.")
# demonstrate a right angle triangle pattern?
n=int(input("enter the number of rows:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end="")
    print()
    # demonstrate Floyd's triangle pattern?
n = int(input("Enter the number of rows: "))
num = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(num, end=" ")
        num += 1
    print()
    # demonstrate a diamond pattern?
n = int(input("Enter the number of rows for the upper half: "))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))
    # demonstrate a mirrored triangle pattern?
n = int(input("Enter the number of rows: "))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
    # what is the sum of the first n natural numbers?
n=int(input("enter a number"))
sum=0 
for i in range(1,n+1):
    sum=sum+i
print(sum)
# what are keywords in Python?
import keyword
print("The keywords in Python are:")
print(keyword.kwlist)
# what are the built-in functions in Python?
import builtins
print("The built-in functions in Python are:")
print(dir(builtins))
# what are the data types in Python?
print("The data types in Python include:")
print(type(5))  # <class 'int'>
print(type(5.0))  # <class 'float'>
print(type("Hello"))  # <class 'str'>
print(type([1, 2, 3]))  # <class 'list'>
print(type((1, 2, 3)))  # <class 'tuple'>
print(type({1, 2, 3}))  # <class 'set'>
print(type({1: "one", 2: "two"}))  # <class 'dict'>
# what are the operators in Python?
print("The operators in Python include:")
print("Arithmetic operators: +, -, *, /, %, **, //")
print("Comparison operators: ==, !=, >, <, >=, <=")
print("Logical operators: and, or, not")
print("Bitwise operators: &, |, ^, ~, <<, >>")
#what are the control flow statements in Python?
print("The control flow statements in Python include:")
print("Conditional statements: if, elif, else")
print("Looping statements: for, while")
print("Control statements: break, continue, pass")
# is Python case-sensitive?
print("Yes, Python is case-sensitive. For example:")
print("Variable 'x' and 'X' are different in Python.")
# how to comment in Python?
print("In Python, you can use the '#' symbol to add a comment. For example:")
print("# This is a comment in Python")
import turtle


turtle.Screen().bgcolor("lightblue")
turtle.color("red")
turtle.Screen ().setup(400,400)
pen=turtle.Turtle()
sides=int(input("Enter the number of sides: "))
angle=360/sides
for i in range(sides):
    pen.forward(100)
    pen.left(angle)
turtle.done()
import turtle

turtle.Screen().bgcolor("purple")
turtle.color("pink")
turtle.Screen ().setup(400,400)
pen=turtle.Turtle()
sides=5
angle=144
for i in range(sides):
    pen.forward(100)
    pen.left(angle)
turtle.done()
import turtle

turtle.Screen().bgcolor("lightblue")
turtle.color("red")
turtle.Screen().setup(400, 400)
pen = turtle.Turtle()
pen.speed(5)

# Draw a spiral pattern
for i in range(70):
    pen.forward(i * 5)
    pen.right(90)
turtle.done()
import turtle

turtle.Screen().bgcolor("lightblue") 
turtle.color("red")
turtle.Screen().setup(400, 400)
pen = turtle.Turtle()
for i in range(4):
    pen.forward(100)
    pen.left(90)
turtle.done()
import turtle

turtle.Screen().bgcolor("lightblue")
turtle.color("red")
turtle.Screen().setup(400, 400)
pen = turtle.Turtle()
for i in range(3):
    pen.forward(100)
    pen.left(90)
turtle.done()
def well_wishes():
    print("Wishing you all the best in your endeavors!")
    print("May your dreams come true and your efforts be rewarded.")
    print("Stay positive and keep striving for greatness!")
    print("Remember, every step forward is a step towards success.")
    print("Good luck and may you achieve everything you desire!")
well_wishes()
def weather_condition():
    print("The weather today is sunny with a high of 25 degrees Celsius.")
    print("There is a light breeze coming from the northwest.")
    print("Humidity levels are at 60%, making it feel comfortable outside.")
    print("No precipitation is expected, so it's a great day to be outdoors!")
    print("Remember to stay hydrated and wear sunscreen if you're spending time in the sun.")
weather_condition()
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y
print("Select operation:")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
choice = input("Enter choice(1/2/3/4): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if choice == '1':
    print("Result:", add(num1, num2))
elif choice == '2':
    print("Result:", subtract(num1, num2))
elif choice == '3':
    print("Result:", multiply(num1, num2))
elif choice == '4':
    print("Result:", divide(num1, num2))
else:
    print("Invalid input")
def calculate_circumference(radius):
    pi = 3.14159
    circumference = 2 * pi * radius
    return circumference
radius = float(input("Enter the radius of the circle: "))
result = calculate_circumference(radius)
print(f"The circumference of the circle is: {result:.2f}")
 #Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant. Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), this function calculates the total amount you should pay.
def total_calc(bill_amount, tip_perc):
    tip_amount = bill_amount * (tip_perc / 100)
    total_amount = bill_amount + tip_amount
    print(f"Bill Amount: ${bill_amount:.2f}")
    print(f"Tip Percentage: {tip_perc}%")
    print(f"Tip Amount: ${tip_amount:.2f}")
    print(f"Total Amount to Pay: ${total_amount:.2f}")
#Example usage:
total_calc(50, 15)
#Define a function to find a cube and define another function which let execute the cube function if the number is divisible by 3
def cube(num):
    return num ** 3

def cube_if_divisible_by_3(num):
    if num % 3 == 0:
        return cube(num)
    else:
        return None
#Example usage:
number = 9
result = cube_if_divisible_by_3(number)
if result is not None:
    print(f"The cube of {number} is {result}")
else:
    print(f"{number} is not divisible by 3, so no cube is calculated.")
    #Write a program to find the factorial using recursive function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
#Example usage:
number = 5
result = factorial(number)
print(f"The factorial of {number} is {result}")
#Write a program to define the shutdown function. The function should print "Shutting down the system..." when called. Then, call the shutdown function to see the output.
def shutdown():
    print("Shutting down the system...")
# Call the shutdown function
shutdown()
word= input("Enter a word: ") 
for letter in word:
    if letter == "a":
        print("The letter 'a' was found in the word.")
        break
    else:
        print(f"The letter '{letter}' is not 'a'.")
print("Finished searching for the letter 'a'.")
    #If the number is divisible by 20, it provides an output "twist." If the number is divisible by 15, it will pass (no output) If the number is divisible by 5, it will give an output “fizz.” If the number is divisible by 3, it will give an output "buzz." Otherwise, it will give the output of that number.
for i in range(1,20):
    if i % 20 == 0:
        print("twist")
    elif i % 15 == 0:
        pass
    elif i % 5 == 0:
        print("fizz")
    elif i % 3 == 0:
        print("buzz")
    else:
        print(i)
        #display 1 to 10 numbers in reverse order and skip the number 5.
for i in range(10, 0, -1):
    if i == 5:
        continue
    print(i)
    # calculate the customer due amount after paying a bill of a certain amount
bill_amount = float(input("Enter the bill amount: "))
payment_amount = float(input("Enter the payment amount: "))
due_amount = bill_amount - payment_amount
print(f"The customer is due to pay: ${due_amount:.2f}")
if due_amount > 0:
    print("The customer still owes money.")
elif due_amount < 0:
    print("The customer has overpaid.")
else:
    print("The customer has paid the exact amount.")
try:
    N=int(input("Enter a number: "))
    print("You entered:", N)
except ValueError as e:
    print("Invalid input. Please enter a valid integer.")
    print("Error details:", e)
try:
    a,b= eval(input("Enter two numbers separated by a comma: "))
    result = a / b
    print("The result of the division is:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except SyntaxError:
    print("Error: Please enter the numbers in the correct format (separated by a comma).")
except Exception as e:
    print("An unexpected error occurred:", e)  
else:
    print("Division performed successfully.")
finally:
    print("This block will always execute, regardless of exceptions.")
# If the value is divided by two, then it will run an infinite loop of the bye.
valid = False
while not valid:
    try:
        N = int(input("Enter a number: "))
        valid = True
        while N % 2 == 0:
            print("Bye")
            break
        valid = True 
    except ValueError as e:
        print("Invalid input. Please enter a valid integer.")
        print("Error details:", e)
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
# write a progrom to know what are prime numbers between 1 to 100 and handle the exception if the user enters a non-integer value.
try:
    lower=int(input("Enter a number: "))
    higher=int(input("Enter another number: "))
    for num in range(lower, higher + 1):
        if num > 1:
            for i in range(2, num):
                if (num % i) == 0:
                    break
            else:
                print(num, "is a prime number")
except ValueError as e:
    print("Invalid input. Please enter valid integers.")
    print("Error details:", e)
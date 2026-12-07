# 🟢 IF Statement Tasks (5)
# EMI Task 
P= float(input("Enter your Loan Amount :"))
R = float(input("Annual % :")) / 12 / 100
I = int(input("Years : ")) * 12

if R == 0:
    EMI = P / I
else:
   EMI = (P * R * (1 + R) ** I) / ((1 + R) ** I - 1)

print("Monthly EMI:", EMI)


# Task 1: Positive Number Checker
# Ask the user to enter a number.
# If the number is positive, print:
# Positive Number
num = float(input("Enter a number :"))
if num > 0:
    print("Positive Number")



# Task 2: Voting Eligibility
# Ask for age.
# If age is 18 or above, print:
# Eligible to Vote
age = int(input("Enter your age :"))
if age >= 18:
    print("Eligible to Vote")

 

# Task 3: Discount Coupon
# Ask for purchase amount.
# If amount is greater than 5000, print:
# Coupon Applied
amt = int(input("Enter Purchase Amount :"))
if amt > 5000:
    print("Coupon Applied")

# Task 4: Free Delivery
# Ask for order value.
# If order value is greater than 1000, print:
# Free Delivery Available
val = float(input("Enter your Order Value :"))
if val > 1000:
    print("Free Delivery Available") 


# Task 5: Login Notification
# Ask for username.
# If username is "admin", print:
# Welcome Admin
username = input("Enter your username :")
if username == "admin":
    print("Welcome Admin")





# 🟡 IF-ELSE Tasks (5)
# Two possible outcomes
# Task 1: Even or Odd
# Ask for a number.
# If even → print "Even"
# Else → print "Odd"

num = int(input("Enter a number :"))
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Task 2: ATM PIN Validation
# Store:
# actual_pin = 1234
# Ask user for PIN.
# Correct → Transaction Success
# Wrong → Transaction Failed
actual_pin = 1234
pin = int(input("Enter your PIN :"))
if pin == actual_pin:
    print("Transaction Success")
else:
    print("Transaction Failed")



# Task 3: Pass or Fail
# Ask marks.
# Marks >= 35 → Pass
# Else → Fail
marks = int(input("Enter your marks :"))
if marks >= 35:
    print("PASS")
else:
    print("FAIL")

# Task 4: Login Validation
# Store: password = "python123"
# Ask user password.
# Correct → Login Successful
# Else → Incorrect Password
password = "python123"
pwd = input("Enter your Password :")
if pwd == password:
    print("Login Successful")
else:
    print("Incorrect Password")

# Task 5: Balance Check
# Ask withdrawal amount.
# Balance:
# balance = 5000
# Amount <= balance → Withdrawal Success
# Else → Insufficient Balance
balance = 5000
wt = int(input("Enter withdrawal amount :"))
if wt <= balance:
    print("Withdrawal Success")
else:
    print("Insufficient Balance")


# 🟠 ELIF Tasks (5)
# Multiple conditions
# Task 1: Grade Calculator
# 90+ → A
# 75+ → B
# 50+ → C
# 35+ → D
# Else → Fail
marks = int(input("Enter your marks :"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
elif marks >= 35:
    print("Grade D")
else:
    print("FAIL")

# Task 2: Income Tax Slab
# Income > 10 Lakhs → 30%
# Income > 5 Lakhs → 20%
# Income > 2 Lakhs → 10%
# Else → No Tax
income = int(input("Enter your Income :"))
if income > 1000000:
    print("30% Tax")
elif income > 500000:
    print("20% Tax")
elif income > 200000:
    print("10% Tax")
else:
    print("NO Tax") 


# Task 3: Employee Bonus
# Experience >= 10 → 30% Bonus
# Experience >= 5 → 20% Bonus
# Experience >= 2 → 10% Bonus
# Else → No Bonus
exp = int(input("Enter your work experience :"))
if exp >= 10:
    print("30% Bonus")
elif exp >= 5:
    print("20% Bonus")
elif exp >= 2:
    print("10% Bonus")
else:
    print("No Bonus")

# Task 4: Internet Speed Rating
# Speed >= 100 → Excellent
# Speed >= 50 → Good
# Speed >= 20 → Average
# Else → Slow
speed = int(input("Enter the internet Speed :"))
if speed >= 100:
    print("Excellent")
elif speed >= 50:
    print("Good")
elif speed >= 20:
    print("Average")
else:
    print("Slow")

# Task 5: Movie Ticket Pricing
# Age < 5 → Free
# Age < 18 → ₹100
# Age < 60 → ₹200
# Else → ₹150
Age = int(input("Enter Your age :"))
if Age < 5:
    print("Free Movie Ticket")
elif Age < 18:
    print("₹100 Movie Ticket")
elif Age < 60:
    print("₹200 Movie Ticket")
else:
    print("₹150 Movie Ticket")


# 🔵 MATCH-CASE Tasks (5)
# Best for menus and fixed options
# Task 1: Day Finder
# Input:
# 1 → Monday
# 2 → Tuesday
# 3 → Wednesday
# ...

day = int(input("Enter a Day Number (1-7) :"))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thrusday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day number")

# Task 2: ATM Menu
# 1 → Deposit
# 2 → Withdraw
# 3 → Balance
# 4 → Exit
# Use match-case.
atm = int(input("Enter ATM menu (1-4) :"))
match atm:
    case 1:
        print("Deposit")
    case 2:
        print("Withdraw")
    case 3:
        print("Balance")
    case 4:
        print("Exit")
    case _:
        print("Invalid Number")

# Task 3: Food Ordering System
# 1 → Burger
# 2 → Pizza
# 3 → Pasta
# 4 → Sandwich
# Print selected item.
order = int(input("Enter food number (1-4) :"))
match order:
    case 1:
        print("Burger")
    case 2:    
        print("Pizza")
    case 3:
        print("Pasta")
    case 4:
        print("Sandwich")
    case _:
        print("Invalid Order Number")


# Task 4: Student Course Selection
# 1 → Python
# 2 → Java
# 3 → DevOps
# 4 → Data Science
# Display course details.
course  = int(input("Enter Course number (1-4)"))
match course:
    case 1:
        print("Python")
    case 2:
        print("Java")
    case 3:
        print("DevOps")
    case 4:
        print("Data Science")
    case _:
        print("Invalid Course Number")

# Task 5: Calculator Menu
# 1 → Addition
# 2 → Subtraction
# 3 → Multiplication
# 4 → Division
# Take two numbers and perform the selected operation using match-case.
num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))
print("\n1 -> Addition\n2 -> Subtraction\n3 -> Multiplication\n4 -> Division")
choice = int(input("Select operation (1-4): "))
match choice:
    case 1:
        print("Result:", num1 + num2)
    case 2:
        print("Result:", num1 - num2)
    case 3:
        print("Result:", num1 * num2)
    case 4:
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Division by zero is not allowed.")
    case _:
        print("Invalid Choice")


# 🚀 Challenge Task (Combines Everything)
# Student Login Portal
# Ask username and password
# Validate using if-else
# After successful login show menu using match-case
# 1. View Profile
# 2. Change Password
# 3. Logout
# Use elif for role-based access:
# Marks >= 90 → Gold Student
# Marks >= 75 → Silver Student
# Marks >= 50 → Bronze Student
# if
# if-else
# elif
# match-case
# input handling
# real-world logic
# Perfect as a mini assignment after completing conditionals.
student = input("Enter Your Username :")
password = input("Enter Your Password :")

if student == "student" and password == "1234":
    print(f"Welcome {student} ")
    marks = int(input("Enter Your Marks :"))
    if marks >= 90:
        print("Gold Student")
    elif marks >= 75:
        print("Siver Student")
    elif marks >= 50:
        print("Bronze Student")
    else:
        print("Below Bronze Student")

    choice = input("Go to Menu (Yes / No) :")
    if choice == "Yes":
        print("Menu\n1 -> View Profile \n2 -> Change Password \n3 -> Logout")
        menu  = int(input("Enter a number (1-3) :"))
        match menu:
            case 1:
                print("Welcome to View Profile Page")
            case 2:
                print("Welcome to Change Password Page")
            case 3:
                print("Welcome to Logout Page")
            case _: 
                print("Invalid Page Number")
    else:
        print("Okay exiting....")
else:
    print("Wrong Username or Password. Try Again.")

             
             
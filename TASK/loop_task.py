# 🟢 FOR LOOP TASKS (5)
# Goal: Understand repetition
# Task 1: Print Numbers 1 to 10
# Output:
# 1
# 2
# 3
# ...
# 10
for num in range(1, 11):
    print(num)




print("_" * 50)
# Task 2: Print Even Numbers
# Output:
# 2
# 4
# 6
# 8
# 10
# ...
# 50
for count in range(2,51,2):
    print(count)


print("-"*50)         
# Task 3: Multiplication Table
# Input:
# 5
# Output:
# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50
num = int(input("Enter Your Number :"))
for i in range(1,11):
    print(f"{num} X {i} : {num * i}")

      
print("-"*50)         
# Task 4: Sum of Numbers
# Calculate:
# 1 + 2 + 3 + ... + 100
sum = 0
for i in range(1,10):
    sum += i 
    print(f"Sum : {sum}") 


print("-"*50)         
# Task 5: Count Vowels
# Input:
# DigitalEdify
# Output:
# Vowels = 5
user = input("Enter Your Characters :")
count = 0
for txt in user:
    if txt.lower() in "aeiou":
        count+=1
print(f"Vowels :{count}")


print("-"*50)         
# 🟡 WHILE LOOP TASKS (5)
# Goal: Unknown number of repetitions
# Task 1: Countdown Timer
# Input:
# 10
# Output:
# 10
# 9
# 8
# ...
# 1
# Time Up
num = int(input("Enter Your Number :"))
while num >= 1:
    print(num)
    num-=1
print("Time Out!")

print("-"*50)         
# Task 2: ATM PIN Validation
# 3 attempts only.
# Correct PIN -> Login Success

user  = int(input("Enter You PIN :"))
corr = 1234
att  = 0
while user != corr and att < 2:
    print("Try Again")
    user  = int(input("Enter You PIN :"))
    att+=1
if user == corr:
    print("Success")
else:
    print("No Atempts Left")



print("-"*50)         
# Task 3: Password Retry
# Keep asking until: python123 is entered.
user = input("Enter Your Password :")
pswd = "python123"
while user != pswd:
    print("Try again!")
    user = input("Enter Your Password :")
print("Login Success")


print("-"*50)         
# Task 4: Guess the Number
# Secret Number:
# 7
# Keep asking until user guesses correctly.

num = input("Guess the Number :")
sec = "7"
while num != sec:
    print("Wrong Guess Try again")
    num = input("Enter Your Number :")

print("Wow Right Guess")


print("-"*50)         
# Task 5: Deposit Until Target Reached
# Target:
# 10000
# Keep accepting deposits until balance reaches target.
reach = 10000
balance = 0
while balance <= reach:
    deposit = int(input("Enter Your Amount :"))
    balance += deposit
    print(f"Current Balance {balance}")

print("Reached Limit")


print("-"*50)         
# 🟠 LOOP + BREAK TASKS (5)
# Task 1: Login System
# Correct credentials:
# username = "admin"
# password = "admin123"
# Use break when login succeeds.
user = "admin"
pswd = "admin123"
while user and pswd :
    username = input("Enter Your Username :")
    paso = input("Enter Your Pssword :")
    if paso == pswd and username == user :
        break
    elif username != user:
        print("Wrong Username")
    else:
        print("wrong Password")

print("Success")



print("-"*50)         
# Task 2: Product Search
# Search: Laptop
# Stop once found.

product = ["laptop", "mobile", "tablet", "desktop"]
for prod in product:
    search = input("Search Product Name :")
    if search.lower() in prod:
        break
    else:
        print("Wrong Product")
print("GREAT!")


print("-"*50)
# Task 3: Student Search by ID
# Find:
# Student ID = 105
# Stop searching after match.
enter = input("Enter Your Id :")
st_id = ["101", "102", "103", "104", "105"]
while enter not in st_id:
    print("Wrong Number")
    enter = input("Enter Your Id :")

print("Success")

    
print("-"*50)
# Task 4: First ERROR in Log File
# logs = ["INFO", "INFO", "ERROR", "INFO"]
# Print first ERROR and stop
logs = ["INFO", "INFO", "ERROR", "INFO"]
for log in logs:
    if log == "ERROR":
        print("Error Find")
        break


print("-"*50)
# Task 5: Exit Menu
# Menu:
# 1. Deposit
# 2. Withdraw
# 3. Exit
# Use break for Exit.
while True:
    print("1. Deposit\n2. Withdraw\n3. Exit")
    user = input("Enter Menu :")

    if  user == "1":
        print("Welcome to Deposit")    
    elif user == "2":
        print("Welcome to Withdraw")
    elif user == "3":
        print("Exit Done")
        break


print("-"*50)
# Task 1: Skip Negative Numbers
# [10, -5, 20, -8, 30]
# Output:
# 10
# 20
# 30
num = [10, -5, 20, -8, 30]
for enter in num:
    if enter <= 0:
        continue
    print(enter)


print("-"*50)
# Task 2: Skip Failed Students
# Marks:
# [90, 25, 80, 30, 75]
# Skip marks below 35.
marks = [90, 25, 80, 30, 75]
for num in marks:
    if num < 35:
        continue
    print(num)


print("-"*50)
# Task 3: Skip Maintenance Servers
# ["web1", "maintenance", "db1"]
# Ignore maintenance server.
services =  ["web1", "maintenance", "db1"]
for work in services:
    if work == "maintenance":
        continue
    print(work)

print("-"*50)
# Task 4: Skip Empty Names
# ["Ravi", "", "John", ""]
# Print valid names only.
name = ["Ravi", "", "John", ""]
for nam in name:
    if nam == "":
        continue
    print(nam)


# Using All Control Structures 
# Simulate a real world Functionality Using
# Conditionals, Loops & Branching

# Simulate Authentication Functionality
# Bank Logins / ATM Withdraws / Password Based Logins etc 

# The User will be given maximum of 3 Attempts 

# The Login password / ATM Pin / OTP 

# PIN Should be 4 Digit Only 

# Assume Correct Pin is stored for Comparison 

# If the pin given is not 4 digit number display error message 

#     -> Transaction Failed 

#     -> Reduce Attempt 

# If the pin given is 4 digit number and is incorrect 

#     -> Transaction Failed 

#     -> Reduce Attempt 

# If the pin given is 4 digit number and is correct 

#     -> Transaction Success  

# After 3 Attempts, display

#     -> Maximum Attempts Reached, Try After 24 Hours 

# -------------------------------------------------------------------




# Eligible for vote, if boy greater then 18 he can vote otherwise not eligable for vote 
# age = int(input("Enter Your Age:"))
# if age >= 18:
#     print("you are eligible for vote")
# else:
#     print ("you are not eligible for vot")


# -------------------------------------------------------------------
# Task 5: Skip Invalid PIN Length
# If PIN is not 4 digits:
# Skip and ask again

# pin = input("Enter PIN:")
# while len(pin) != 4:
#     if len(pin) < 4:
#         pin = input("Enter PIN:")
#         print("SUCCESS")
#         continue
        
    
        
        
# student = input("Enter Your Username :")
# password = input("Enter Your Password :")

# if student == "Prince" and password == "1234":
#     print(f"Welcome {student} ")
#     marks = int(input("Enter Your Marks :"))
#     if marks >= 90:
#         print("Gold Student")
#     elif marks >= 75:
#         print("Siver Student")
#     elif marks >= 50:
#         print("Bronze Student")
#     else:
#         print("Below Bronze Student")

#     choice = input("Go to Menu (Yes / No) :")
#     if choice == "Yes":
#         print("Menu\n1 -> View Profile \n2 -> Change Password \n3 -> Logout")
#         menu  = int(input("Enter a number (1-3) :"))
#         match menu:
#             case 1:
#                 print("Welcome to View Profile Page")
#             case 2:
#                 print("Welcome to Change Password Page")
#             case 3:
#                 print("Welcome to Logout Page")
#             case _: 
#                 print("Invalid Page Number")
#     else:
#         print("Okay exiting....")
# else:
#     print("Wrong Username or Password. Try Again.")

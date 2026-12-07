# Exceptions Handling

#When No Errors -> Nothing To Handle 

print("Program Exception Started")

num1 = 10
num2 = 5

print("Result: ", num1,num2)

print("Program Execution Completed")

print("="*50)


#When Errors Come -> 

# print("Program Exception Started")

# num1 = 10
# num2 = "5"

# print("Result: ", num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'

# print("Program Execution Completed")

# print("="*50)

print("Program Exception Started")

num1 = 10
num2 = "5"
try:
    print("Result: ", num1/num2) 
except:
    print("WARNING Don't divide Numerics With Strings, Pass Only Numeric Values")
print("Program Execution Completed")

print("="*50)



print("Program Exception Started")

num1 = 10
num2 = 5
try:
    print("Result: ", num1/num2) 
except:
    print("WARNING Don't divide Numerics With Strings, Pass Only Numeric Values")

print("Program Execution Completed")

print("="*50)



# print("Program Exception Started")

# num1 = 10
# num2 = 0

# print("Result: ", num1/num2) #ZeroDivisionError: division by zero

# print("Program Execution Completed")

# print("="*50)


print("Program Exception Started")

num1 = 10
num2 = 0
try:
    print("Result: ", num1/num2) 
except:
    print("OOPS!!! Check This - ")
print("Program Execution Completed")

print("="*50)



# # When We COme Accross Multiple Errors 
# print("Program Exception Started")

# data = [1,2,3,0,4]

# for num in data:
#     print(1/num) # 1/1 - 1/2 - 1/three - 1/0 - 1/4
#         # TypeError: unsupported operand type(s) for /: 'int' and 'str'
#         # ZeroDivisionError: division by zero
# print("Program Execution Completed")

# print("="*50)


# When We COme Accross Multiple Errors 
print("Program Exception Started")

data = [1,2,'three',0,4]

for num in data:

    try:
        print(1/num) # 1/1 - 1/2 - 1/three - 1/0 - 1/4
        # TypeError: unsupported operand type(s) for /: 'int' and 'str'
        # ZeroDivisionError: division by zero
    except TypeError:
        print("OOPS!! TypeError: unsupported operand type(s) for /: 'int' and 'str' ")

    except ZeroDivisionError:
            print("OOPS!! ZeroDivisionError: division by zero")
    

print("Program Execution Completed")

print("="*50)


# else when no error 
print("Program Exception Started")

num1 = 10
num2 = 3
try:
    print("Result: ", num1/num2) 
except:
    print("OOPS!!! Check This - ")
else:
    print("Calculation Successful")

print("Program Execution Completed")

print("="*50)

 
 
# else when no error came
print("Program Exception Started")

num1 = 10
num2 = 0
try:
    print("Result: ", num1/num2) 
except:
    print("OOPS!!! Check This - ")
else:
    print("Calculation Successful")

print("Program Execution Completed")

print("="*50)


 
# finally  - Run this code for Sure 
print("Program Exception Started")

num1 = 10
num2 = 0
try:
    print("Result: ", num1/num2) 
except:
    print("OOPS!!! Check This - ")
else:
    print("Calculation Successful")
finally:
    print("closing all Opened files streams  & Database connections")
print("Program Execution Completed")

print("="*50)
 


 # Without User Defined Exceptions
age = int(input("Enter your age:"))

if age>18:
    print("Vote")
else:
    print("no Vote")


# Create User Defined exception
class underAgeError(Exception):
    pass

age = int(input("Enter your age:"))

if age<18:
    # print("Vote")
    
    #raise TypeError # unreleted error
    raise underAgeError("Below 18 Age")
else:
    print("You Vote")


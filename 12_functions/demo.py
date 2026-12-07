# functions are a block of code that is designed to perform a specific task. Functions allow you to encapsulate code into reusable blocks, making your code more organized, modular, and easier to maintain. In Python, functions are defined using the def keyword, followed by the function name and parentheses. Functions can take parameters (inputs) and can return values (outputs).

# Functional Programming 

# Without Functions 

# User One Wants To Calculate Mathematical Operations For Below Values
num1 = 10
num2 = 5 

# Mathematical Operations
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)


print('=' * 50)

# User Two Wants To Calculate Mathematical Operations For Below Values
num1 = 20
num2 = 10 

# Mathematical Operations
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print('=' * 50)

# User Three Wants To Calculate Mathematical Operations For Below Values
num1 = 30
num2 = 10 

# Mathematical Operations
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print('=' * 50)



# With Functions

def math_ops():
    print(num1 + num2)
    print(num1 - num2)
    print(num1 * num2)
    print(num1 / num2)
    
# User One Wants To Calculate Mathematical Operations For Below Values
num1 = 10
num2 = 5 
math_ops()
print('=' * 50)
# User Two Wants To Calculate Mathematical Operations For Below Values
num1 = 20
num2 = 10 
math_ops()
print('=' * 50)
# User Three Wants To Calculate Mathematical Operations For Below Values
num1 = 30
num2 = 10 
math_ops()
print('=' * 50)

# math_ops(1,2) # TypeError: math_ops() takes 0 positional arguments but 2 were given

# Functions With Parameters 
def math_ops(num1, num2): # num1, num2 are Parameters
    print(num1 + num2)
    print(num1 - num2)
    print(num1 * num2)
    print(num1 / num2)
    
# math_ops() # TypeError: math_ops() missing 2 required positional arguments: 'num1' and 'num2'
math_ops(10,5)
print('=' * 50)
math_ops(20,10)
print('=' * 50)
math_ops(30,10)
print('=' * 50)


# Processes data 
def email_id(email):
    print(f"Email Id is {email.lower() + '@gmail.com'}")

email_id('JohnDoe')


print('=' * 50)


# Positional Arguments :- Positional arguments are the most common type of arguments. They are passed to a function in the order in which they are defined in the function signature.
def emp_info(emp_id, emp_name, emp_email):
    print(f"The Employee {emp_id} Name is {emp_name} and the Email is {emp_email} ")

emp_info(101,"Prince", "prince@gmail.com") # Positional Arguments 

# Keyword Arguments :- Keyword arguments are passed to a function by explicitly specifying the name of the parameter and its corresponding value. This allows you to provide arguments in any order, as long as you specify the parameter names.
def profile(id, username, posts):
    print(f"The user {id} has the username {username} and has made {posts}")
print('=' * 50)
profile(101,posts = 100, username = "princz.1")


print('=' * 50)
# Default Arguments :- Default arguments are parameters that have a default value assigned to them in the function definition. If a value is not provided for a default argument when the function is called, the default value will be used.

def frnds(name,age,city,country = "India"):
    print(f"The Friend {name} is {age} year old and his from {city} in {country}")

frnds("Prince", 21, "Pune") # Default Argument is used for country
frnds("Mike", 23, "New York", "USA") # Custom Argument is used for country


# Placement Requirement Default Arguments:- Default arguments must come after all non-default arguments in the function definition.
# def employee_info(emp_name,emp_email,emp_location,org_name="IBM",emp_mobile):
    #  print(f"Hi {emp_name} your email is {emp_email} and working for {org_name} at location {emp_location}")



# Arbitrary Positional Arguments :- Arbitrary positional arguments allow you to pass a variable number of arguments to a function. In Python, you can use the *args syntax to achieve this. The *args parameter collects any additional positional arguments passed to the function into a tuple.

# Without Arbitrary Positional Arguments
def add_numbers(n1):
    print(n1)

def add_numbers_two(n1,n2):
    print(n1 + n2)
    
def add_numbers_three(n1,n2,n3):
    print(n1 + n2 + n3)
    
def add_numbers_ten(n1,n2,n3,n4,n5,n6,n7,n8,n9,n10):
    print(n1 + n2 + n3 + n4 + n5 + n6 + n7 + n8 + n9 + n10)
    
add_numbers(1)
add_numbers_two(1,2)
add_numbers_three(1,2,3)
add_numbers_ten(1,2,3,4,5,6,7,8,9,10)

# Online Google Calculator 

print('=' * 50)


# With Arbitrary Positional Arguments
def add_numbers(*numbers):
    print(numbers)
    
add_numbers(1)
add_numbers(1,2)
add_numbers(1,2,3)
add_numbers(1,2,3,4,5,6,7,8,9,10)

print('=' * 50)

# Add Numbers 
def add_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num 
    print(f"Total Sum Is {total}")

add_numbers(1)
add_numbers(1,2)
add_numbers(1,2,3)
add_numbers(1,2,3,4,5,6,7,8,9,10)

print('=' * 50)


# Profile Information 
def profile(*info):
    print(info)
    
profile("Ravi") 
profile("Ravi","Krishna") 
profile("Ravi","Krishna",34) 
profile("Ravi","Krishna",34,False,9.5,{"key":"hello"})

print('=' * 50)

# Real World Use Case w.r.t Ecommerce Cart Functionality 
def cart_value_total(*products):
    total_cost_cart = 0
    for product_price in products:
        total_cost_cart += product_price
    print(f"Total Cart Value is {total_cost_cart}")
    
cart_value_total(89) # only one product 
cart_value_total(89,595,1800) # only three product 

print('=' * 50)    

# Arbitrary Positional Arguments
def data(*info):
    print(info)

data("prince", 23, "newcar")

print('=' * 50)



# Arbitrary Keyword Arguments
def dora(**profile):
    print(profile)

dora(username = "dora.tehh", followers = 16000, posts = 30) #{'username': 'dora.tehh', 'followers': 16000, 'posts': 30}


def profile(**dora):
    for get in dora:
        print(dora[get])

profile(username = "dora.tehh", followers = 16000, posts = 30,)



# Real World Use Case -> https://i.ytimg.com/vi/tfZOZWVb81M/hq720.jpg?sqp=-oaymwEYCJUDENAFSFryq4qpAwoIARUAAIhC0AEB&rs=AOn4CLD61RCES1Oo8OL919n3tkbqnBt2yA

# Real World Use Case -> jan=3000, feb=4500, mar=9000 

# Real World Use Case -> jan=2000, feb=4000, mar=5000, apr=1000, may=2000, jun=4000

# Requirement: Calculate Total Transactions Amount and Number Of Transactions Made 
# Real World Use Case -> jan=3000, feb=4500, mar=9000 (16500 - 3 Transactions)
# Real World Use Case -> jan=2000, feb=4000, mar=5000, apr=1000, may=2000, jun=4000 (18000 - 6 Transactions)


def bob(**transactions):
    total_transactions_value = 0
    total_transactions_count = 0
    for data in transactions:
        total_transactions_value += transactions[data]
        total_transactions_count += 1
    print(f"The total amount of transaction {total_transactions_value} for {total_transactions_count} transaction")

bob(jan=3000, feb=4500, mar=9000)

print('=' * 50)

bob(jan=2000, feb=4000, mar=5000, apr=1000, may=2000, jun=4000)

print('=' * 50)


# Without return 
def sum(a,b):
    a + b

print(sum(5,5)) # NONE

print('=' * 50)


# With return 
def add(a,b):
    return a + b 

add(10,5)
print(add(10,5))

print('=' * 50)


# Problem 
# def add(a,b):
#     print(a+b)
    
# # function composition
def sub(c,d,e): # c + d - e 
    print(add(c,d) - e) # None - 5 TypeError: unsupported operand type(s) for -: 'NoneType' and 'int'


sub(3,4,5) # None - 5 = 2

# Problem Fix With return
def add(a,b):
    return a + b 
    
# function composition
def sub(c,d,e): # c + d - e 
    print(add(c,d) - e) 
    
sub(3,4,5) # 7 - 5 = 2

print('=' * 50)

# If you use return, Make sure it's the last part of statement to be executed 
def add(a,b):
    print("Calculations Started")
    return a + b 
    print("Calculations Completed") # Code is structurally unreachable
    
print(add(1,2))
    
print('=' * 50)

# if you have multiple return statements, first return will be considered 
a = 50
b = 60
a = 70 

print(a) # 50 

print('=' * 50)

def math_ops(a,b):
    return a + b 
    return a - b # Code is structurally unreachable
    return a * b # Code is structurally unreachable 

print(math_ops(2,3)) # 5

print('=' * 50)

# def math_ops(a,b):
#     return a + b return a - b 
#     return a + b, return a - b 

def math_ops(a,b,operator):
    if operator == "+":
        return a + b 
    elif operator == "-":
        return a - b 
    elif operator == "*":
        return a * b 
    else:
        return "Invalid Operator Given"

print(math_ops(2,3,"+"))
print('=' * 50)
print(math_ops(2,3,"*"))
print('=' * 50)
print(math_ops(2,3,"$"))
print('=' * 50)
    
# local scope lifetime exists only within the function 
def add():
    la = 20 #local - inside the function
    mb = 40 #local - inside the function

    #Access within the function 
    print(la + mb)

add()

#print(la) # name 'la' is not defined. Did you mean: 'a'?
#print(mb) # name 'la' is not defined. Did you mean: 'a'?

def add(ab,bc): # ab and bc are local scope
    print(ab)
    print(bc)

add(1,2)

#print(ab) # name 'la' is not defined. Did you mean: 'a'?
#print(bc) # name 'la' is not defined. Did you mean: 'a'?

print("=" * 50)

# Global Scope 
ga = 100 # global scope - outside the function

def add(la, mb):
    print(la)
    print(mb)
    print(ga) # inside function - accessing global function

add(1,2) 
print(ga) # outside the function 

print("=" * 50)

# name conflicts
ga = 500 #global scope - outside function
def add(ab,bc,ga): 
    print(ab)
    print(bc)
    print(ga) #Preferance is given to local variable
    print(globals()['ga']) #point to 500 i.e global scope
 
add(1,2,3) 
print(ga) #outside function - accessing global function

print("=" * 50)

# Global Variable outside the function
count = 0 
print(count)
def increment():
    global count 
    count+=1  # cannot access local variable 'count' where it is not associated with a value
    return count

print(increment())

print("=" * 50)

#Without Lambda functions
def add(a,b):
    return a + b

print(add(1,2))

print("=" * 50)


#With Lambda functions
#lambda argument:expression
lambda a, b: a+b
#print((lambda function)(argument)) #IILF-Immediately Invoked Lambda Expression
print((lambda a, b: a+b) (11,20)) #IILF

print("=" * 50)

#without Lambda Funtion
def is_even_num(num):
    if num % 2 == 0:
        return True
    else:
        return False

print(is_even_num(2))
print("=" * 50)

#with Lambda Funtion
#lambda argument:expression
lambda num : num % 2 == 0
print((lambda num : num % 2 == 0)(4))
#print((lambda function)(argument)) #IILF-Immediately Invoked Lambda Expression
print((lambda num : num % 2 == 0)(5))

print("=" * 50)

#without lambda function 
def emp(emp_name, email, location):
    print(f"Hi {emp_name} your email is {email} and work location is {location}")

emp("prince","prince01@gmail.com", "Banswara")


print("=" * 50)

#with lambda function 
#lambda argument:expression
lambda emp_name, email, location : print(f"Hi {emp_name} your email is {email} and work location is {location}")

#print((lambda function)(argument)) #IILF-Immediately Invoked Lambda Expression
print((lambda emp_name, email, location : (f"Hi {emp_name} your email is {email} and work location is {location}")
) ("Shubh", "Shubh01@gmail.com", "Busstand"))
    
print("=" * 50)

#Without Higher Order Funtion - map()
# Write a script/program to take a list of numbers and return the square of list of numbers
#[1,2,3,4,5]  ==> [1,4,9,16,25]

def sq(number):
    square = []
    for num in number:
        square.append(num * num)
    return square

print(sq([1,2,3,4]))

print("=" * 50)

# with  Higher Order Funtion - map() 
# Write a script/program to take a list of numbers and return the square of list of numbers
#[1,2,3,4,5]  ==> [1,4,9,16,25]
#map(functionk,iterable)
# function -> lambda -> lambda argument:expression

lambda num : num * num 
#map(functionk,iterable)
map((lambda num : num * num), [1,2,3,4])  
print(map((lambda num : num * num), [1,2,3,4]))
print(list(map((lambda num : num * num), [1,2,3,4])))


print("=" * 50)


#Real World Use Case - Ecommerce Application 
products = [
    {"name":"Laptop","price": 80000,"discount":10},
    {"name":"Phone","price": 50000,"discount":5},
    {"name":"Headphone","price": 2000,"discount":15},
    {"name":"Charger","price": 1500,"discount":0},
    {"name":"Camera","price": 30000,"discount":20},

    {"name":"Tablet","price": 25000,"discount":10},
    {"name":"Monitor","price": 12000,"discount":8},
    {"name":"Keyboard","price": 2000,"discount":5},
    {"name":"Mouse","price": 1000,"discount":0},
    {"name":"Printer","price": 15000,"discount":12},

    {"name":"SmartPhone","price": 7000,"discount":18},
    {"name":"Speaker","price": 3500,"discount":10},
    {"name":"PowerBank","price": 1800,"discount":7},
    {"name":"Router","price": 2500,"discount":5},
    {"name":"HardDisk","price": 6000,"discount":15},
    
    {"name":"SSD","price": 5500,"discount":20},
    {"name":"Webcam","price": 2200,"discount":10},
    {"name":"Microphone","price": 3000,"discount":12},
    {"name":"Projctor","price": 40000,"discount":25},
    {"name":"Drone","price": 75000,"discount":30},

    {"name":"TV","price": 45000,"discount":18},
    {"name":"GamingConsole","price": 38000,"discount":15},
    {"name":"VRHeadset","price": 20000,"discount":22},
    {"name":"GraphicCard","price": 65000,"discount":10},
    {"name":"MotherBoard","price": 12000,"discount":8},
]


# In real World i can have more than 50k records
#Requitment : Give prices after applying discounts without higher order function

prices_after_discount = []

for product in products:
    print(product)
    price = product['price']
    print(f"Price of Product: {price}")

    discount = product['discount']
    print(f"Discount of Product: {discount}")

    price_after_discount = price - (price * discount / 100)#price -  price * discount / 100
    print(f"Price after Discount: {price_after_discount}")

    #Adding discounted price to prices_after_discount
    prices_after_discount.append(price_after_discount)


print("Prices after discounts: ",prices_after_discount)


print("=" * 50)

# In real World i can have more than 50k records
#Requitment : Give prices after applying discounts without higher order function

lambda product:product['price'] - product['price'] * product['discount'] / 100

map((lambda product:product['price'] - product['price'] * product['discount'] / 100),products)

print(list(map((lambda product:product['price'] - product['price'] * product['discount'] / 100),products)))

prices_after_discount = list(map((lambda product:product['price'] - product['price'] * product['discount'] / 100),products))

print("=" * 50)

print(f"Prices After Discount with map: {prices_after_discount}")
print("=" * 50)


 

# without  Higher Order Funtion - filter() 
# Write a script/program to take a list of numbers and return the even of list of numbers
#[1,2,3,4,5,6,7,8,9,10]  ==> [2,4,6,8,10]

def eve(num1):
    even_list = []
    for num in num1:
        if num % 2 == 0:
            even_list.append(num)
    return even_list

print(eve([1,2,3,4,5,6,7,8,9,10]))


print("=" * 50)

# with Higher Order Funtion - filter() 
# Write a script/program to take a list of numbers and return the even of list of numbers
#[1,2,3,4,5,6,7,8,9,10]  ==> [2,4,6,8,10]
#filter(functionk,iterable)
# function -> lambda -> lambda argument:expression

lambda num: num % 2 == 0
list(filter((lambda num: num % 2 == 0),([1,2,3,4,5,6,7,8,9,10])))

print(list(filter((lambda num: num % 2 == 0),([1,2,3,4,5,6,7,8,9,10]))))



#Real World Use Case - Ecommerce Application 
products = [
    {"name":"Laptop","price": 80000,"discount":10},
    {"name":"Phone","price": 50000,"discount":5},
    {"name":"Headphone","price": 2000,"discount":15},
    {"name":"Charger","price": 1500,"discount":0},
    {"name":"Camera","price": 30000,"discount":20},

    {"name":"Tablet","price": 25000,"discount":10},
    {"name":"Monitor","price": 12000,"discount":8},
    {"name":"Keyboard","price": 2000,"discount":5},
    {"name":"Mouse","price": 1000,"discount":0},
    {"name":"Printer","price": 15000,"discount":12},

    {"name":"SmartPhone","price": 7000,"discount":18},
    {"name":"Speaker","price": 3500,"discount":10},
    {"name":"PowerBank","price": 1800,"discount":7},
    {"name":"Router","price": 2500,"discount":5},
    {"name":"HardDisk","price": 6000,"discount":15},
    
    {"name":"SSD","price": 5500,"discount":20},
    {"name":"Webcam","price": 2200,"discount":10},
    {"name":"Microphone","price": 3000,"discount":12},
    {"name":"Projctor","price": 40000,"discount":25},
    {"name":"Drone","price": 75000,"discount":30},

    {"name":"TV","price": 45000,"discount":18},
    {"name":"GamingConsole","price": 38000,"discount":15},
    {"name":"VRHeadset","price": 20000,"discount":22},
    {"name":"GraphicCard","price": 65000,"discount":10},
    {"name":"MotherBoard","price": 12000,"discount":8},
]


# In real World i can have more than 50k records
#Requitment : Give me premium product i.e products above 25000 without Higher Order Funtion - filter() 

print("=" * 50)
print("=" * 50)

premium_prod = []

for product in products:
    # print(product)

    price = product['price']
    # print(f"Price of Product {price}")

    if price > 25000:
        print("Premium Product :" ,product)
        premium_prod.append(product)

print("=" * 50)
print("All Premium Product :", premium_prod)

print("=" * 50)

# In real World i can have more than 50k records
#Requitment : Give me premium product i.e products above 25000 with Higher Order Funtion - filter()

filter((lambda product : product['price'] > 25000),products)
print(filter((lambda product : product['price'] > 25000),products))
print("=" * 50)
print(list(filter((lambda product : product['price'] > 25000),products)))

premium_prod = list(filter((lambda product : product['price'] > 25000),products))

print("=" * 50)
for product in premium_prod:
    print(product['name'],product['price'])
print("=" * 50)



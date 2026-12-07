# Tuples 

# Empty Tuples 
empty_tuple = ()
print(empty_tuple) # ()
print(type(empty_tuple)) # <class 'tuple'>

empty_tuple = tuple()
print(empty_tuple) # ()
print(type(empty_tuple)) # <class 'tuple'>

# Tuple With Numeric Data 
data = (10,20,30,40,50)
print(data) # (10, 20, 30, 40, 50)

# Tuple With Text Data 
data = ("python","ai","cloud")
print(data) # ('python', 'ai', 'cloud')

# Tuple With Mixed Data 
data = (10,20,30,"python","ai",5.5,True)
print(data) # (10, 20, 30, 'python', 'ai', 5.5, True)

# Accessing Data In tuple 
data = (10,20,30,40,50)
print(data) # (10, 20, 30, 40, 50)

# First Element 
first_element = data[0]
print(first_element) #10

# Last Element 
last_element = data[-1]
print(last_element) # 50

# Unknown Element 
# unknown_element = data[10] # IndexError: tuple index out of range
# print(unknown_element)

# Slicing In tuple is Same As Strings 
data = (10,20,30,40,50)
print(data[1:3:1]) # 20,30 
print(data[0:5:2]) # 10,30,50 

# Access Individual Elements 
data = (10,20,30,40,50)
print(data[0])
print(data[1])
print(data[2])
print(data[3])
print(data[4])

# Access Individual Elements -> 10k elements 
data = (10,20,30,40,50,100000)
print(data[0])
print(data[1])
print(data[2])
print(data[3])
print(data[4])
# print(data[9999])

print("=" * 50)

# Access Individual Elements -> 10k elements 
data = (10,20,30,40,50,100000)

for num in data:
    print(num)

print("=" * 50)

# Apply Operators -> Requirement: Multiply Each Number With 10     
data = (10,20,30,40,50)
for num in data:
    print(num * 10) #100 200 300 400 500
    
print("=" * 50)

# Apply Operators -> Requirement: Give Courses In Capital Form 
data = ("python","ai","cloud")
print(data)
for course in data:
    print(course.upper()) # PYTHON AI CLOUD

print("=" * 50)


# Apply Operators -> Requirement: Give Only Even Numbers
data = (10,20,35,45,50)
for num in data:
    if num % 2 == 0:
        print(num) # 10 20 50
        
print("=" * 50)

# Duplicates Allowed
data = (10,20,10,30,10,40,50,10)
print(data) # (10, 20, 10, 30, 10, 40, 50, 10)

print("=" * 50)

# Insertion Order Preserved
data = (10,20,10,30,10,40,50,10)
print(data) # (10, 20, 10, 30, 10, 40, 50, 10)

print("=" * 50)

# Tuple Operations / Methods 
print(dir(data))

# no any operation methods bcoz tuple is immutable, we can only use index() and count() methods.
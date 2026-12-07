# Sets 

# Empty Set 
empty_set = {} # This is not Set, This is Dictionary, Empty Set Cannot Be Created With {}
print(empty_set) # {}
print(type(empty_set)) #<class 'dict'> 

# Empty Set 
empty_set = set() 
print(empty_set) #set()
print(type(empty_set)) #<class 'set'>

# Set With Numeric Data 
data = {10,20,30,40,50} # Set is Unordered
print(data) # {50, 20, 40, 10, 30}
print(type(data)) #<class 'set'>

data = [10,20,30,40,50] # List is Ordered
print(data) # [10, 20, 30, 40, 50]
print(type(data)) # <class 'list'>

# Set With Text Data 
data = {"python","ai","cloud"}
print(data) # {'cloud', 'python', 'ai'}

# Set With Mixed Data 
data = {10,20,30,"python","ai",5.5,True}
print(data)  # {True, 10, 20, 30, 5.5, 'python', 'ai'}

# Accessing Data In Sets 
data = {10,20,30,40,50}
print(data) # {50, 20, 40, 10, 30}

# First Element 
# first_element = data[0] # TypeError: 'set' object is not subscriptable
# print(first_element)

# # Last Element 
# last_element = data[-1]
# print(last_element)

# Access Individual Elements 
# data = {10,20,30,40,50}
# print(data[0])
# print(data[1])
# print(data[2])
# print(data[3])
# print(data[4])

print("=" * 50)

# Access Individual Elements -> 10k elements 
data = {10,20,30,40,50,100000}

for num in data:
    print(num) # 100000, 40, 10, 50, 20, 30

print("=" * 50)

# Apply Operators -> Requirement: Multiply Each Number With 10     
data = {10,20,30,40,50} 
for num in data:
    print(num * 10) # 400, 100, 200, 300, 500
    
print("=" * 50)

# Apply Operators -> Requirement: Give Courses In Capital Form 
data = {"python","ai","cloud"} 
print(data) # {'cloud', 'python', 'ai'}
for course in data:
    print(course.upper()) # CLOUD, PYTHON, AI

print("=" * 50)

# Apply Operators -> Requirement: Give Only Even Numbers
data = {10,20,35,45,50}
for num in data:
    if num % 2 == 0:
        print(num) # 50, 10, 20
        
print("=" * 50) 

# Duplicates Allowed
data = {10,20,10,30,10,40,50,10} 
print(data) # {50, 20, 40, 10, 30} # here duplicates are not allowed, only unique values are stored in set

print("=" * 50)

# Insertion Order Preserved
data = {10,20,10,30,10,40,50,10}
print(data) # {50, 20, 40, 10, 30} # here insertion order is not preserved, set is unordered collection of data

print("=" * 50) 

# Set Operations / Methods 
print(dir(data))

#  [ 'add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection', 'intersection_update', 'isdisjoint', 'issubset', 'issuperset', 'pop', 'remove', 'symmetric_difference', 'symmetric_difference_update', 'union', 'update']


print("=" * 50)

data = {10,20,30,40,50} 
print(data) # {50, 20, 40, 10, 30}
print(type(data)) # <class 'set'>

data = frozenset({10,20,30,40,50})
print(data) # frozenset({10, 20, 30, 40, 50})
print(type(data)) # <class 'frozenset'>

print("=" * 50)

print(dir(data))

# [ 'copy', 'difference', 'intersection', 'isdisjoint', 'issubset', 'issuperset', 'symmetric_difference', 'union']
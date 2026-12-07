
#  [ 'add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection', 'intersection_update', 'isdisjoint', 'issubset', 'issuperset', 'pop', 'remove', 'symmetric_difference', 'symmetric_difference_update', 'union', 'update']

# Sets Methods / Operations 

# add(): Add element to set 
data = {10,20,30,40,50}
print(data) # {50, 20, 40, 10, 30}
data.add(10) # 10 is already present in set, so it will not be added again
print(data) # {50, 20, 40, 10, 30}
data.add(60) # 60 is not present in set, so it will be added
print(data) # {50, 20, 40, 10, 30, 60}

# update(): Add Multiple element to set 
data = {10,20,30,40,50} 
print(data) # {50, 20, 40, 10, 30}
data.update({60,70,80})
print(data) # {50, 20, 40, 10, 30, 70, 80, 60}

# pop(): Remove Random Element 
data = {10,20,30,40,50}
print(data) # {50, 20, 40, 10, 30}
data.pop() 
print(data) # {50, 20, 40, 10} # Random Element is Removed 

# remove(): Remove Element By Value 
data = {10,20,30,40,50} 
print(data) # {50, 20, 40, 10, 30}
data.remove(30) # 30 is present in set, so it will be removed
# data.remove(300) # KeyError: 300
print(data) # {50, 20, 40, 10} # 30 is removed from set

# discard(): Remove Element By Value 
data = {10,20,30,40,50}
print(data) # {50, 20, 40, 10, 30}
data.discard(30) # 30 is present in set, so it will be removed
data.discard(300) # 300 is not present in set, so it will not raise any error
print(data) # {50, 20, 40, 10} # 30 is removed from set 

# clear(): Remove All and Empties Set
data = {10,20,30,40,50}
print(data) # {50, 20, 40, 10, 30}
data.clear() # Removes all elements from the set
print(data) # set()

# copy(): Create Copy
data = {10,20,30,40,50}
print(data) # {50, 20, 40, 10, 30}
backup = data.copy() # Creates a copy of the set
print(backup) # {50, 20, 40, 10, 30} # backup is a copy of data

# Special Methods Specific To Sets (Math Related Ops)
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

# union(): Combines Sets 
print(s1.union(s2)) 
print(s1 | s2) # {50, 20, 70, 40, 10, 80, 60, 30}

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
# intersection(): Gets Common Elements From Sets 
print(s1.intersection(s2))
print(s1 & s2) # {40, 50}
print(s1) # {50, 20, 40, 10, 30}
print(s2) # {50, 70, 40, 80, 60}

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
# intersection_update(): Gets Common Elements From Sets, Updates Calling Set 
print(s1.intersection_update(s2)) # here s1 is updated with common elements from s1 and s2
# print(s2.intersection_update(s1)) # s2 = {40, 50} # here s2 is updated with common elements from s1 and s2
print(s1) # {40, 50}
print(s2) # {50, 70, 40, 80, 60}

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
# difference(): Removes Common Elements From Set and Gives Unique Elements 
print(s1.difference(s2)) # {10, 20, 30} # here s1 is not updated, it gives unique elements from s1 
print(s2.difference(s1)) # {60, 70, 80} # here s2 is not updated, it gives unique elements from s2
print(s1 - s2) # {10, 20, 30} # here s1 is not updated, it gives unique elements from s1
print(s1) # {50, 20, 40, 10, 30}
print(s2) # {50, 70, 40, 80, 60}


s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
# difference_update(): Removes Common Elements From Set and Gives Unique Elements, Updates Calling Set  
print(s1.difference_update(s2)) # {10, 20, 30}
print(s1) # {10, 20, 30}
print(s2) # {50, 70, 40, 80, 60}

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
# symmetric_difference(): Removes Common Elements From Set and Takes Combined Elements From Both The Sets 
print(s1.symmetric_difference(s2)) # {10, 20, 30, 70, 80, 60} # here s1 and s2 are not updated, it gives unique elements from both the sets 
print(s1 ^ s2) # {10, 20, 30, 70, 80, 60} # here s1 and s2 are not updated, it gives unique elements from both the sets
print(s1) # {50, 20, 40, 10, 30}
print(s2) # {50, 70, 40, 80, 60}

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
# symmetric_difference_update(): Removes Common Elements From Set and Takes Combined Elements From Both The Sets, , Updates Calling Set   
print(s1.symmetric_difference_update(s2)) # here s1 is updated with unique elements from both the sets 
print(s1) # {10, 20, 30, 70, 80, 60}
print(s2) # {50, 70, 40, 80, 60}

# issubset(): Checks If Given Set is a Subset Of Another Set 
s1 = {10,20,30,40,50}
s2 = {60,70,80}
s3 = {40,50}

print(s1.issubset(s2)) # False
print(s3.issubset(s1)) # True

# issuperset(): Checks If Given Set is a Superset Of Another Set 
s1 = {10,20,30,40,50} 
s2 = {60,70,80}
s3 = {40,50}

print(s1.issuperset(s2)) # False
print(s3.issuperset(s1)) # True
print(s1.issuperset(s3)) # True

# isdisjoint(): Checks If Sets Have No Common Elements
s1 = {10,20,30,40,50}
s2 = {60,70,80}
s3 = {40,50}
print(s1.isdisjoint(s2)) # True 
print(s1.isdisjoint(s3)) # False
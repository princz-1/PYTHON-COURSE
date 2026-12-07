# ['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']


# List Methods / Operations
data = [10,20,30,40,50]
print(data)

# append(): Adds Element To End Of The List 
data.append(60)
print(data)
# data.append(70,80,90)
data.append([70,80,90]) # what if i add list inside list let's see
print(data) # it's working [10, 20, 30, 40, 50, 60, [70, 80, 90]]


data = [10,20,30,40,50]
print(data)

# extend(): Adds Iterable To List 
#data.extend(60,70,80) # list.extend() takes exactly one argument (3 given)
data.extend([60,70,80,90]) # it's add iterable list inside list in single square breaces [10, 20, 30, 40, 50, 60, 70, 80, 90]
print(data)


data = [10,20,40,50]
print(data)
# insert(): Add Element On Specific Position Based On Index 
data.insert(1,15) # [10, 15, 20, 40, 50]
print(data)

data = [10,20,30,40,50]
print(data)
# pop(): Removes An Element, By Default Last Element
data.pop()
print(data) # [10,20,30,40]

# if index is provided, removes specific element 
data = [10,20,30,40,50]
print(data)
data.pop(2)
print(data) # [10, 20, 40, 50]

# data.pop(20) # IndexError: pop index out of range
print(data)


data = [10,20,30,40,50]
# remove(): Remove Element By Value 
#data.remove(100) # list.remove(x): x not in list
print(data)

data.remove(10) # Here is remove specific number of data by using remove 
print(data) # [20, 30, 40, 50] 


data = [10,20,10,30,10,40,50,10]
print(data)
#what if try to  Remove All 10's in list  
data.remove(10) # Only first One 10 Removed
print(data)#[20, 10, 30, 10, 40, 50, 10]



data = [10,20,10,30,10,40,50,10]
print(data)
# but using for Remove All 10's 
for num in data:
    if num == 10: 
        data.remove(num) 
print(data)  # [20, 30, 40, 50]



data = [10,20,10,30,10,40,50,10]
print(data)
#but using while loop for Remove All 10's 
while 10 in data:
    data.remove(10)
print(data) # [20, 30, 40, 50]


data = [10,20,30,40,50]
print(data)
# clear(): Removes All Elements and Empties 
data.clear() #[]
print(data)


data = [10,20,30,40,50]
print(data)
# index(): Used To get Index Position Of Value
data.index(20)
print(data)
print(data.index(30)) # Position Of 30 (2)


data = [10,20,30,40,50]
data = [10,20,10,30,10,40,50,10]
print(data)
# count(): Count Of The Number Of Occurrences 
print(data.count(10)) # 4


data = [10,20,30,40,50]
print(data)
# reverse(): Reverses List 
data.reverse()
print(data) #[50, 40, 30, 20, 10]


data1 = [10,20,40,30,50]
data = ["a","d","b","c"]
print(data)
# sort(): Sorts Lists, Default is Ascending Order 
data.sort() 
data1.sort() 
print(data) # ['a', 'b', 'c', 'd']
print(data1) # [10, 20, 30, 40, 50]


data = [10,20,40,30,50]
print(data)
data.sort(reverse=True) # Descending Order
print(data) # [50, 40, 30, 20, 10]



data = [10,20,30,40,50]
print(data)
# Use of Copy operation
backup = data # when we use = operator its copy reference of data list to backup list and any changes in data list will affect backup list
backup = data.copy() # when we use copy its copy current list to backup list and any changes in data list will not affect backup list
data.append(20)
print(backup)
print(data)


# Requirement, Store Multiple Employee PAN ID's    
pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D","ABCDE1234E","ABCDE1234A","ABCDE1234D"]
print(pan_ids) # Before
pan_ids[0] = "DEFGH1234P"
print(pan_ids[0]) 
print(pan_ids) # After


# at the end we saw list are mutable data type bcoz it's change original list 
 



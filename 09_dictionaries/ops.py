
# ['clear', 'copy', 'fromkeys', 'get', 'items', 'keys', 'pop', 'popitem', 'setdefault', 'update', 'values']

# Dict Methods / Operations 

data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}

# update(): Add / Update Items In Dictionary 
data.update({"a":"apricot"}) # If key is already present, then updates it 
print(data) # {'a': 'apricot', 'b': 'banana'}

data.update({"c":"cheery"}) # If key is not present, then adds it 
print(data) # {'a': 'apricot', 'b': 'banana', 'c': 'cheery'}

# pop(): Remove Item By Key 
data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}
# data.pop("b")
print(data.pop("b")) # banana
print(data) # {'a': 'apple'} 

data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}
# popitem(): Remove Last Item 
data.popitem() 
print(data) # {'a': 'apple'}

# clear(): Removes Everything and Empties Dictionary 
data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}
data.clear() 
print(data) #{}

data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}
# get(): used to get the value for key 
data.get("a") 
print(data.get("a")) # apple
print(data.get("z")) #None

# keys(): Used To get Keys 
data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}
data.keys()
print(data.keys()) #dict_keys(['a', 'b'])

for key in data.keys():
    print(key) # a b 

data = {"a":"apple","b":"banana"}
print(data)    # {'a': 'apple', 'b': 'banana'}
# values(): Used  To get Values
data.values() 
print(data.values()) #dict_values(['apple', 'banana'])

for value in data.values():
    print(value) # apple banana
    

data = {"a":"apple","b":"banana"}
print(data)    # {'a': 'apple', 'b': 'banana'}
# items(): Used To get Keys & Values
data.items()
print(data.items()) #dict_items([('a', 'apple'), ('b', 'banana')])
for item in data.items():
    print(item) # ('a', 'apple') ('b', 'banana')

data = {"a":"apple","b":"banana"}
print(data)    # {'a': 'apple', 'b': 'banana'}
# setdefault(): returns a value of key, if the key is already present
# if key doesn't exist, then adds the item and returns the value 
data.setdefault("b","blueberry") # b is already present, so returns original the value of b
print(data.setdefault("b","blueberry")) # banana

print(data.setdefault("c","cherry")) # cherry       
print(data)  # {'a': 'apple', 'b': 'banana', 'c': 'cherry'} 

data = {"a":"apple","b":"banana"}
print(data) # {'a': 'apple', 'b': 'banana'}
# copy(): Makes Dictionary Copy 
backup = data.copy()
print(backup) # {'a': 'apple', 'b': 'banana'}       
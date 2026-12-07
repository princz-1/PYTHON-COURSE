# Working With JSON
import json

student = {
    "id": "101",
    "name": "Prince",
    "emial": "Prince@gmail.com",
    "courses": ["Python" , "ai" , "cloud"],
    "gpa": 9.5
}

print(type(student))
print(student)

# Write above data to JSON File
with open('student.json', 'w') as file_data:
    json.dump(student, file_data)

print("="*50)

# Write above data to JSON File Indentation
with open('student.json', 'w') as file_data:
    json.dump(student, file_data, indent=4)

print("="*50)

# Read Data from JSON File
with open('student.json', 'r') as file_data:
    data = json.load(file_data)
    print(data)
    print(type(data))

print("="*50)

# Requirment: Get student Name & Number of courses he joined from student.js file
with open('student.json', 'r') as file_data:
    data = json.load(file_data)
    # print(data)
    # print(type(data))
print("Student Name : ", data['name'])
print("Student Joined Courses : ", data['courses'])
print("Student Enrolled Courses : ", len(data['courses']))
print("="*50)


# File Based - dump() and load()

# Object Based - dumps() and loads()


student = {
    "id": "101",
    "name": "Prince",
    "emial": "Prince@gmail.com",
    "courses": ["Python" , "ai" , "cloud"],
    "gpa": 9.5
}


print(type(student))
print(student)

print("="*50)
# dumps(): Convert Python dictionary to jason string 
json_data = json.dumps(student)
print(json_data)  
print(type(json_data))  
print("="*50)

# loads(): Convert data to Python dictionary  

string_data = '{"id": "101","name": "Prince","emial": "Prince@gmail.com","courses":["Python" , "ai" , "cloud"],"gpa": 9.5}'

print(string_data)  
print(type(string_data))
print("="*50)

python_data = json.loads(string_data)
print(python_data)
print(type(python_data))



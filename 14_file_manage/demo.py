#File Management with Python 

# Syntax - 1 
# file = open("file_path","mode") 
# file = open("file.txt","r") 

# file_data = open("14_file_manage/file.txt","r") FileNotFoundError: [Errno 2] No such file or directory: '14_file_manage/file.txt'
# print(file_data)

file_data = open("file.txt","r") 
print(file_data)

print(file_data.closed) #False -->Still Open
file_data.close() # Flush and close the IO object (explicit closing)
print(file_data.closed) # True --> Now File Is Closed


print("="*50)


# Syntax - 2 (Recommended)
with open("file.txt", 'r') as file_data:
    print(file_data)


print(file_data.closed) #True --> Now File is Closed (implicit Closing)
# file_data.close() # Flush and close the IO object (explicit closing)
# print(file_data.closed) # True --> Now File Is Closed


print("="*50)

#Read Data From File
with open("file.txt", 'r') as file_data:
    print(file_data.read())


print("="*50)

#Create File on Disk 
with open("write.txt", "w" ) as file_data:
    print("Creating File")
    print(file_data)
print("="*50)



#Write/Update Data to File/Disk 
with open("write.txt", "w" ) as file_data:
    print("Creating File")
    print(file_data.write("This file was created using Python - on disk"))
print("="*50)


# Delete File From Disk
file_path = "write.txt"
# os.remove(file_path) NameError: name 'os' is not defined. Did you forget to import 'os'?

import os
os.remove(file_path)

print("="*50)

